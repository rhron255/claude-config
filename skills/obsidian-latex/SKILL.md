---
name: obsidian-latex
description: Write and fix LaTeX math inside Markdown (.md) files the way Obsidian renders it, following the conventions of the Obsidian LaTeX Suite plugin, and expand LaTeX Suite shorthand (e.g. `@a`, `x/y`, `RR`, `pmat`, `xhat`, `sr`, `=>`) into real LaTeX. Use this skill whenever the user asks to write math notes, solutions, proofs, exercises, homework (ממן / matala), formulas, matrices, row reduction or equations in a .md / Obsidian file, asks to "write it in LaTeX" in markdown, pastes notes containing LaTeX Suite triggers, or when math renders wrong in Obsidian, even if they don't say "LaTeX" or "Obsidian".
---

# LaTeX in Obsidian Markdown

Obsidian renders math with MathJax, not a full LaTeX compiler. The output should be a `.md` file that looks right in Obsidian's reading view and stays easy to edit by hand with the LaTeX Suite plugin. That plugin shapes the style: its snippets produce a specific, consistent LaTeX vocabulary (`\frac{}{}`, `^{2}`, `x_{1}`, `\mathbb{R}`, `\begin{pmatrix}`...). Writing in that same vocabulary means the user's own edits and yours look the same.

## Delimiters

- Inline math: `$...$`, no space just inside the dollars (`$x^{2}$`, not `$ x^2 $`). Obsidian won't render `$ x$` reliably.
- Display math: `$$` on its own line, content on the lines between, `$$` on its own line:

  ```
  $$
  A = \begin{pmatrix}
  1 & 2 \\
  3 & 4
  \end{pmatrix}
  $$
  ```
- Leave a blank line before and after a display block when it sits between paragraphs; inside a list item, indent the `$$` block to the item's indent level.
- Do not use `\[ \]` or `\( \)`: Obsidian doesn't treat them as math delimiters in Markdown. For multi-line derivations prefer `\begin{aligned}` inside `$$` (what LaTeX Suite inserts) over `align`/`equation`, which are numbered top-level environments and fragile inside `$$`.
- A literal dollar sign in prose is `\$`.

## Style (match LaTeX Suite's output)

Always brace scripts, even single characters: `x^{2}`, `a_{ij}`, `x_{1}`, `e^{-1}`, `A^{-1}`, `A^{T}`. This is what the plugin emits, and it prevents bugs like `x^10` → x¹0.

| Write | Not |
|---|---|
| `\frac{a}{b}` | `a/b` in display math, `{a \over b}` |
| `\sqrt{ x }`, `\sqrt[3]{ x }` | `x^(1/2)` |
| `\text{if } x > 0` | bare words in math (they render italic, without spaces) |
| `\mathbb{R}`, `\mathbb{C}`, `\mathbb{N}`, `\mathbb{Z}`, `\mathbb{Q}` | `R`, `\R` (not defined in MathJax by default) |
| `\mathbf{v}` or `\vec{v}` for vectors | plain `v` when the text distinguishes vectors |
| `\cdot`, `\times` | `*` |
| `\leq`, `\geq`, `\neq`, `\pm`, `\to`, `\implies`, `\iff`, `\in`, `\subseteq`, `\cap`, `\cup`, `\emptyset`, `\infty` | `<=`, `>=`, `!=`, `->`, `=>` |
| `\left( \frac{a}{b} \right)` around tall content | plain `( )` around fractions/sums |
| `\lvert x \rvert`, `\lVert v \rVert` | `|x|` when it may confuse Markdown tables |
| `\sin`, `\cos`, `\ln`, `\log`, `\exp`, `\det`, `\lim`, `\max`, `\operatorname{rank}`, `\operatorname{tr}` | `sin x` (renders as italic s·i·n) |
| `\dots` / `\cdots` / `\vdots` / `\ddots` | `...` |

Accents: `\hat{x}`, `\bar{x}`, `\dot{x}`, `\tilde{x}`, `\vec{x}`, `\underline{x}`. Sets: `\{ x \in \mathbb{R} \mid x > 0 \}`. Spacing in integrals: `\int_{0}^{1} f(x) \, dx`. Partial derivatives: `\frac{\partial f}{\partial x}`.

## Environments

All go inside `$$ ... $$`. Rows end with `\\`, columns are separated by `&`, one row per line.

- Matrices: `pmatrix` ( ), `bmatrix` [ ], `Bmatrix` { }, `vmatrix` | | (determinant), `Vmatrix` ‖ ‖.
- Augmented matrix (linear systems): `array` with a vertical bar:
  ```
  \left( \begin{array}{ccc|c}
  1 & 2 & 3 & 4 \\
  0 & 1 & -1 & 2
  \end{array} \right)
  ```
- Multi-step derivations: `\begin{aligned} ... \end{aligned}`, aligning on `&=`.
- Piecewise: `f(x) = \begin{cases} x & x \geq 0 \\ -x & x < 0 \end{cases}`.
- Systems of equations: `\begin{cases}` or `\left\{ \begin{aligned} ... \end{aligned} \right.`.
- Identity: write out `\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}` (or `I_{n}`).

### Row reduction (Gaussian elimination)

Put the elementary row operation over an arrow with `\xrightarrow{}`. Inside the label, the arrow that means "replace row by" can be `\to` or a nested `\xrightarrow{}`; both are valid notation. `R_{1} \xrightarrow{} R_{1} - 2R_{2}` is intentional, so don't "fix" it. If the user's existing notes already use one form, match it; otherwise use `\to`. Other operations: `R_{1} \leftrightarrow R_{2}`, `R_{3} \to \frac{1}{2}R_{3}`. Several ops on one arrow stack with `\xrightarrow{\substack{R_{2} \to R_{2} - R_{1} \\ R_{3} \to R_{3} - 2R_{1}}}`:

```
$$
\begin{pmatrix}
2 & 5 & 8 \\
1 & 2 & 3
\end{pmatrix}
\xrightarrow{R_{1} \to R_{1} - 2R_{2}}
\begin{pmatrix}
0 & 1 & 2 \\
1 & 2 & 3
\end{pmatrix}
\xrightarrow{R_{1} \leftrightarrow R_{2}}
\begin{pmatrix}
1 & 2 & 3 \\
0 & 1 & 2
\end{pmatrix}
$$
```

For long chains, break into several `$$` blocks (one or two steps each) so the page doesn't scroll sideways, and say in prose what was done if it isn't obvious.

## Things that break in Obsidian

- Markdown runs before MathJax, so in inline math: `*` and `_` pairs can turn into italics (prefer `\cdot`, and brace subscripts), `|` breaks tables (use `\lvert`/`\vert`/`\mid` inside tables), and a line starting with `-`, `+` or `1.` inside a display block can become a list. Keep display blocks contiguous: no blank lines inside `$$ ... $$`.
- Undefined macros render as red text. Stick to standard LaTeX/AMS (`amsmath`, `amssymb`) plus MathJax extras that Obsidian loads (`\cancel`, `\boxed`, `\xrightarrow`, `\operatorname`). Don't use `\newcommand` unless asked; define it once in the file if you must.
- Right-to-left notes (Hebrew, Arabic): keep each formula fully inside its own `$...$`, put punctuation outside the dollars, and don't split a formula across RTL words. Display math is safest for anything longer than a few symbols, because inline math inside an RTL line can visually reorder around it.

## Expanding LaTeX Suite shorthand

Users of this plugin sometimes type its triggers in plain text (in a chat message or in a note where snippets didn't fire). When the input contains these, convert them to the LaTeX the plugin would have produced, e.g. `@a` → `\alpha`, `x/y` → `\frac{x}{y}`, `xsr` → `x^{2}`, `RR` → `\mathbb{R}`, `pmat` → a `pmatrix` environment, `xhat` → `\hat{x}`, `=>` → `\implies`, `mk`/`dm` → inline/display delimiters. Only expand inside math or where the intent is clearly math, because ordinary words like `and`, `set`, `text` or `sum` are triggers too. The full trigger table is in `references/latex-suite-snippets.md`; read it when you meet shorthand you don't recognize.

## Before finishing

Re-read the math you wrote and check: every `{` has its `}`, every `\begin{X}` has `\end{X}`, `\left` pairs with `\right` (use `\right.` for an invisible one), each matrix row has the same number of `&`, and every `$` / `$$` is closed. These are the usual causes of a whole note rendering as raw text.
