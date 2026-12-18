---
name: linear-algebra-1
description: Solve and prove Linear Algebra 1 problems (Open University course 20109, vol. A, chapters 1-4) using only the definitions and theorems from the user's definitions dictionary, cited by their exact numbers and wording. Use for any ממן / מטלה / matala / homework / exam question in אלגברה לינארית - fields, linear systems, row reduction (דירוג), צורה קנונית, F^n, צירוף לינארי, תלות לינארית, בסיס, פורשת, matrices, מטריצה הפיכה, מטריצות אלמנטריות, דטרמיננטה, כלל קרמר, מטריצה מצורפת, תמורות - even when the user just pastes a question or a PDF page.
---

# Linear Algebra 1 - solving with the course dictionary

The source of truth is the user's dictionary of definitions and theorems ("מילון הגדרות אלגברה לינארית", artifact `WkN8UKCuRBJbt6bgUygGMy`). It is copied into `references/`. Solutions must be built from those statements and nothing else. That is what the course graders expect.

## References (read only what you need)

| File | Contents |
|---|---|
| `references/index.md` | One line per card: number, section, type, question. **Grep this first** (e.g. `grep "3.10" index.md`, `grep "הפיכה" index.md`). |
| `references/chapter-1.md` | מערכות משוואות לינאריות: 1.1 פעולות על קבוצה, 1.2 שדות, 1.3 n-יות, 1.4-1.5 משוואות ומערכות, 1.6 מטריצת המקדמים, 1.7 מערכות שקולות, 1.8 שקולות-שורה, 1.9 שיטת החילוץ, 1.10 מדרגות, 1.11 הצגה קנונית, 1.12 כמות הפתרונות, 1.13 הומוגניות, 1.14 מערכות n×n |
| `references/chapter-2.md` | המרחב F^n: 2.2 ℝ²/ℝ³ גיאומטרי, 2.3 הצגות פרמטריות, 2.5 צירופים לינאריים, 2.6 תלות לינארית, 2.7 בסיסים ל-F^n |
| `references/chapter-3.md` | מטריצות: 3.1-3.3 סימון/שחלוף/חיבור, 3.4-3.5 כפל ותכונותיו, 3.6 ריבועיות, 3.7 כתיב וקטורי Ax=b, 3.8 הפיכות, 3.9 אלמנטריות, 3.10 אפיונים להפיכות (משפט 3.10.6), העתקה לינארית |
| `references/chapter-4.md` | דטרמיננטות: 4.1 הגדרה, 4.2 משפט הפיתוח, 4.3 תכונות, 4.4 התאפסות, 4.5 מכפלה, 4.6 כלל קרמר, 4.7 מצורפת, 4.8 תמורות, 4.9 פונקציית נפח |

Each card has a **ש** (the question) and a **ת** (the binding statement). A card's heading is its citable number, e.g. `### משפט 1.12.2 [משפט]`.

## Rules

1. **Only allowed results.** Justify every non-trivial step with a definition or theorem from the references. Cite it by its exact number ("לפי משפט 3.10.6", "לפי הגדרה 2.6.1"). Before applying a theorem, check its hypotheses explicitly, such as "square", "n vectors in F^n", "homogeneous", or "|A|≠0".
2. **Quote definitions verbatim.** When a proof rests on a definition, write it with the wording in the **ת** of the card. Don't paraphrase, and don't substitute a textbook version from memory.
3. **Real numbers only.** Some headings are not citable numbers: "מבוסס על …", "סעיף 2.7", "סיכום פרק 1", "מסקנה מ-4.3.3", "שאלה 3.7.1", "דוגמה 1 בסעיף 1.9". For these, cite the underlying numbered results the heading lists, or the section ("ראו סעיף 1.9"). Never invent a number. There are gaps on purpose, for example 2.1, 2.4, 2.7.2 and 4.8.6.
4. **Scope.** The dictionary covers vol. A, chapters 1-4. Rank, dimension, general vector spaces, subspaces, eigenvalues and inner products are **not** in it. If a step seems to need them, derive it from listed results (e.g. use 2.6.6 or 3.10.6 instead of rank arguments). If that's impossible, tell the user plainly that the step goes beyond the dictionary rather than using it silently.
5. **The book's notation** (see the references):
   - determinant `|A|` (not det)
   - transpose `A^t`
   - row and column `[A]_i^r`, `[A]_j^c`
   - minor matrix `A_{ij}^M`
   - `\operatorname{adj}A`
   - `\mathbf{M}_{m\times n}(F)`, `\mathbf{M}_n(F)`, `I_n`, `O_{m\times n}`
   - elementary matrix `\varphi(I)`
   - vectors bold, `\mathbf{e}_1,\ldots,\mathbf{e}_n` written as columns
   - row operations `R_i \to R_i - cR_1`, `R_i \leftrightarrow R_j`, `R_i \to tR_i`
6. **The book's Hebrew terms:** שקולת-שורה, מטריצת מדרגות (קנונית), איבר פותח, משתנה קשור / חופשי, עקבית, מטריצת המקדמים (המצומצמת), פתרון טריוויאלי, בלתי תלויה לינארית, פורשת, בסיס סדור. Answer in Hebrew unless the user writes in another language.

## Workflow

1. **Classify** the question by topic, and grep `references/index.md` for its keywords and any theorem numbers mentioned.
2. **Read** the relevant cards in the chapter file. Usually that means one section plus the summary or "שיטה" cards. The method cards give the expected procedure:
   - solving a system: סיכום פרק 1 / 1.9
   - checking spanning: chapter 2, "מבוסס על 1.12.1…"
   - inverse via `[A|I]`: chapter 3, "מבוסס על 3.9.4 ו-3.9.10"
   - determinant by row reduction: chapter 4, "מבוסס על 4.3.2–4.3.8"
3. **Solve.** Show each row operation and each logical step, with its citation inline (e.g. `(לפי משפט 1.12.1)`). For "הוכח/הפרך" questions, give a full proof from the definitions, or a concrete counterexample that you verify.
4. **Verify the computation** before presenting it, using a quick Python check (sympy or fractions): row reduction, determinant, inverse, product, or plugging a solution back in. Fix any mismatch. Don't report unverified numbers.
5. **End** with a short conclusion sentence that answers exactly what was asked, e.g. "למערכת אינסוף פתרונות", "הוקטורים בלתי תלויים", or "A הפיכה ו-...".

## Output format

- In chat: Hebrew prose, with math in `$...$` / `$$...$$`.
- When writing into the user's Obsidian notes (`solutions/*.md`), also follow the **obsidian-latex** skill. Match the existing style: a `#### שאלה X.Y.Z` heading, sub-parts as `א:`, `ב:`, …, and matrices as `pmatrix` blocks in display math.

## Updating the dictionary

If the user edits the artifact, re-sync it:
1. Download `index.html` with `read_file` (`paths: ["index.html"]`) on slug `f0e7063b-3558-4e8c-8a56-a547e394e514`.
2. Run `python scripts/extract.py <saved index.html> references`.

The script needs `beautifulsoup4`. The current copy was taken from artifact version `1794640092-d609` and contains 183 cards.
