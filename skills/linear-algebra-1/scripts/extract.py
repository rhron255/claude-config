import json, re, sys
from bs4 import BeautifulSoup, NavigableString, Tag

src = open(sys.argv[1], encoding="utf-8").read()
start = src.index('[{"id"')
cards, _ = json.JSONDecoder().raw_decode(src[start:])

MATHBB = {"R": r"\mathbb{R}", "C": r"\mathbb{C}", "Q": r"\mathbb{Q}", "N": r"\mathbb{N}", "Z": r"\mathbb{Z}"}
SYM = {"−": "-", "×": r"\times", "⋯": r"\cdots", "…": r"\ldots", "∈": r"\in", "∣": r"\mid",
       "→": r"\to", "↔": r"\leftrightarrow", "⊕": r"\oplus", "ℓ": r"\ell", "≤": r"\le", "≥": r"\ge",
       "⟺": r"\iff", "⋮": r"\vdots", "∉": r"\notin", "⊆": r"\subseteq", "⊂": r"\subset", "∩": r"\cap",
       "∪": r"\cup", "∀": r"\forall", "∃": r"\exists", "λ": r"\lambda", "α": r"\alpha", "β": r"\beta",
       "∅": r"\emptyset", "⇒": r"\Rightarrow", "⋅": r"\cdot", "∑": r"\sum", "δ": r"\delta", "σ": r"\sigma",
       "≠": r"\neq", "↦": r"\mapsto", "∘": r"\circ", "⊥": r"\perp", "θ": r"\theta", "∞": r"\infty",
       "∗": r"\ast", "\ue020": r"\not", "′": "'", "φ": r"\varphi", "⟶": r"\longrightarrow", "τ": r"\tau", "&": r"\&"}

def cls(t):
    return t.get("class", []) if isinstance(t, Tag) else []

def rows_of(node):
    """Direct vlist rows of a KaTeX vlist construct, as (top, span) sorted top-most first."""
    out = []
    for r in node.select(":scope > .vlist-t > .vlist-r > .vlist > span"):
        m = re.search(r"top:(-?[\d.]+)em", r.get("style", ""))
        if m:
            out.append((float(m.group(1)), r))
    return sorted(out, key=lambda x: x[0])

def kids(n):
    return "".join(tex(ch) for ch in n.children).strip()

def tex(node):
    if isinstance(node, NavigableString):
        s = str(node).replace("​", "")
        return "".join(SYM.get(ch, ch) + (" " if ch in SYM and SYM[ch].startswith("\\") else "") for ch in s)
    c = cls(node)
    if any(k in c for k in ("strut", "pstrut", "vlist-s", "mspace", "fix", "frac-line", "nulldelimiter")):
        return ""
    if node.name == "svg":
        d = node.find("path")["d"] if node.find("path") else ""
        return {"M145": "|", "M403": "[", "M347": "]"}.get(d.split(" ")[0], "")
    if "mrel" in c and node.get_text() == "∣":
        return r"\mid "
    if node.get_text() == "∣" and not node.find(class_="mrel"):
        return "|"
    if "msupsub" in c:
        parts = []
        for top, r in rows_of(node):
            parts.append(("^" if top < -2.8 else "_") + "{" + kids(r) + "}")
        parts.sort(key=lambda p: p[0] != "_")
        return "".join(parts)
    if "mfrac" in c:
        rows = [kids(r) for _, r in rows_of(node)]
        rows = [r for r in rows if r]
        return r"\frac{" + rows[0] + "}{" + (rows[1] if len(rows) > 1 else "") + "}"
    if "op-limits" in c:
        rows = rows_of(node)
        texts = [kids(r) for _, r in rows]
        if len(texts) == 3:
            return texts[1] + "_{" + texts[2] + "}^{" + texts[0] + "}"
        if len(texts) == 2:
            return texts[0] + "_{" + texts[1] + "}"
        return "".join(texts)
    if "accent" in c and "mord" in c:
        body = node.find(class_="accent-body")
        acc = body.get_text() if body else ""

        inner = [kids(r) for _, r in rows_of(node) if not r.find(class_="accent-body")]
        cmd = {"^": r"\hat", "~": r"\tilde", "ˉ": r"\bar", "¯": r"\bar", "→": r"\vec", "⃗": r"\vec"}.get(acc, r"\hat")
        return cmd + "{" + "".join(inner) + "}"
    if "mathrm" in c and "mop" in cls(node.parent):
        return r"\operatorname{" + node.get_text() + "}"
    if "mtable" in c:
        grid, spec = [], ""
        for ch in node.find_all(recursive=False):
            if "vertical-separator" in cls(ch):
                spec += "|"
            elif any("col-align" in k for k in cls(ch)):
                grid.append([kids(r) for _, r in rows_of(ch)])
                spec += "c"
        if not grid:
            return ""
        nrows = max(len(g) for g in grid)
        lines = [" & ".join(g[i] if i < len(g) else "" for g in grid) for i in range(nrows)]
        if "|" in spec:
            return r"\begin{array}{" + spec + "}" + r" \\ ".join(lines) + r"\end{array}"
        return r"\begin{matrix}" + r" \\ ".join(lines) + r"\end{matrix}"
    if ("mopen" in c or "mclose" in c) and node.get_text() in "{}" and node.get_text():
        return "\\" + node.get_text()
    if "mathbb" in c:
        t = node.get_text()
        return "".join(MATHBB.get(ch, ch) for ch in t)
    if "mathbf" in c:
        return r"\mathbf{" + node.get_text() + "}"
    if "katex" in c:
        h = node.find(class_="katex-html")
        return tex(h) if h else ""
    return "".join(tex(ch) for ch in node.children)

def fix(m):
    m = re.sub(r"\\not\s*=", lambda _: "\\neq ", m)
    for o, cl, env in (("[", "]", "bmatrix"), ("(", ")", "pmatrix"), ("|", "|", "vmatrix")):
        m = m.replace(o + r"\begin{matrix}", r"\begin{" + env + "}").replace(r"\end{matrix}" + cl, r"\end{" + env + "}")
    m = re.sub(r"\\\{\\begin\{matrix\}(.*?)\\end\{matrix\}", r"\\begin{cases}\1\\end{cases}", m)
    m = re.sub(r"\\begin\{matrix\}(.*?& =.*?)\\end\{matrix\}", r"\\begin{aligned}\1\\end{aligned}", m)
    m = re.sub(r"[\[(]\\begin\{array\}(\{[^}]*\})(.*?)\\end\{array\}[\])]", r"\\left[\\begin{array}\1\2\\end{array}\\right]", m)
    return m

def convert(html):
    soup = BeautifulSoup(html, "html.parser")
    for d in soup.select("span.katex-display"):
        d.replace_with("\n$$" + fix(re.sub(r"\s+", " ", tex(d.find(class_="katex"))).strip()) + "$$\n")
    for k in soup.select("span.katex"):
        k.replace_with("$" + fix(re.sub(r"\s+", " ", tex(k)).strip()) + "$")
    for b in soup.find_all("b"):
        b.replace_with("**" + b.get_text() + "**")
    for li in soup.find_all("li"):
        prefix = "1. " if li.parent and li.parent.name == "ol" else "- "
        li.replace_with(prefix + li.get_text().strip() + "\n")
    t = soup.get_text()
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()

CH = {"1": "מערכות משוואות לינאריות", "2": "המרחב F^n", "3": "מטריצות", "4": "דטרמיננטות"}
SEC = {'1.1':'פעולות על קבוצה','1.2':'שדות','1.3':'n-יות','1.4':'משוואות לינאריות','1.5':'מערכות לינאריות','1.6':'מטריצת המקדמים','1.7':'מערכות שקולות','1.8':'מטריצות שקולות-שורה','1.9':'שיטת החילוץ','1.10':'מטריצות מדרגות','1.11':'ההצגה הקנונית','1.12':'כמות הפתרונות','1.13':'מערכות הומוגניות','1.14':'מערכות מסדר n×n',
 '2.2':'ℝ² ו-ℝ³ – מבט גיאומטרי','2.3':'הצגות פרמטריות','2.5':'צירופים לינאריים','2.6':'תלות לינארית','2.7':'בסיסים ל-F^n',
 '3.1':'סימון מטריצות','3.2':'שורות ועמודות','3.3':'חיבור וכפל בסקלר','3.4':'כפל מטריצות','3.5':'תכונות הכפל','3.6':'מטריצות ריבועיות','3.7':'כתיב וקטורי','3.8':'מטריצות הפיכות','3.9':'מטריצות אלמנטריות','3.10':'אפיונים להפיכות',
 '4.1':'הגדרת הדטרמיננטה','4.2':'משפט הפיתוח','4.3':'תכונות הדטרמיננטה','4.4':'התאפסות הדטרמיננטה','4.5':'דטרמיננטה של מכפלה','4.6':'כלל קרמר','4.7':'המטריצה המצורפת','4.8':'תמורות','4.9':'פונקציית נפח'}
import os
outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
bych = {}
for cd in cards:
    bych.setdefault(cd["sec"].split(".")[0], []).append(cd)
for ch, lst in bych.items():
    out = [f"# פרק {ch}: {CH[ch]}\n", "מקור: מילון ההגדרות (אלגברה לינארית 1, כרך א). הניסוח כאן הוא הניסוח המחייב.\n"]
    cur = None
    for cd in lst:
        if cd["sec"] != cur:
            cur = cd["sec"]; out.append(f"\n## {cur} {SEC[cur]}\n")
        out.append(f"### {cd['ref']} [{cd['kind']}]\n**ש:** {convert(cd['q'])}\n\n**ת:** {convert(cd['a'])}\n")
    open(os.path.join(outdir, f"chapter-{ch}.md"), "w", encoding="utf-8").write("\n".join(out))
print(len(cards))

# one-line-per-card index for grepping
idx = ["# אינדקס: מספר | סעיף | סוג | שאלה (פרטים מלאים בקובץ chapter-N.md)\n"]
for cd in cards:
    q = re.sub(r"\s+", " ", convert(cd["q"]).replace("**", ""))
    idx.append(f"{cd['ref']} | {cd['sec']} {SEC[cd['sec']]} | {cd['kind']} | {q}")
open(os.path.join(outdir, "index.md"), "w", encoding="utf-8").write("\n".join(idx) + "\n")
