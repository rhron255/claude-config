# Obsidian LaTeX Suite default snippets: trigger → LaTeX

Source: the plugin's cheatsheet and `src/default_snippets.js` (github.com/artisticat1/obsidian-latex-suite). `$0`, `$1` mark cursor stops in the plugin; here they mean "the content goes here". `x` stands for any single letter.

## Delimiters and text
| Trigger | LaTeX |
|---|---|
| `mk` | `$ $` (inline math) |
| `dm` | `$$` newline … newline `$$` (display block) |
| `text`, `"` | `\text{ }` |
| `beg` | `\begin{ } … \end{ }` |

## Scripts, fractions, roots
| Trigger | LaTeX |
|---|---|
| `sr` | `^{2}` |
| `cb` | `^{3}` |
| `rd` | `^{ }` |
| `_` | `_{ }` |
| `sts` | `_\text{ }` |
| `invs` | `^{-1}` |
| `conj` | `^{*}` |
| `dag` | `^{\dagger}` |
| `ee` | `e^{ }` |
| `x1` (letter + digit) | `x_{1}` |
| `xnn`, `xii`, `xjj`, `xp1` | `x_{n}`, `x_{i}`, `x_{j}`, `x_{n+1}` (also `ynn`, `yii`, `yjj`) |
| `sq` | `\sqrt{ }` |
| `3rt` (digit + rt) | `\sqrt[3]{ }` |
| `//` | `\frac{ }{ }` |
| `x/` then content | `\frac{x}{…}`; `(a+b)/` → `\frac{a+b}{…}` |

## Fonts and accents
| Trigger | LaTeX |
|---|---|
| `x,.` or `x.,` | `\mathbf{x}` (Greek: `\boldsymbol{\alpha}`) |
| `bf` | `\mathbf{ }` |
| `rm` | `\mathrm{ }` |
| `xhat` / `hat` | `\hat{x}` |
| `xbar` / `bar` | `\bar{x}` |
| `xdot` / `dot` | `\dot{x}` |
| `xddot` / `ddot` | `\ddot{x}` |
| `xtilde` / `tilde` | `\tilde{x}` |
| `xvec` / `vec` | `\vec{x}` |
| `xund` / `und` | `\underline{x}` |
| `Re`, `Im` | `\mathrm{Re}`, `\mathrm{Im}` |
| `trace` | `\mathrm{Tr}` |
| `det` | `\det` |
| `LL`, `HH` | `\mathcal{L}`, `\mathcal{H}` |
| `RR`, `CC`, `ZZ`, `NN`, `QQ` | `\mathbb{R}`, `\mathbb{C}`, `\mathbb{Z}`, `\mathbb{N}`, `\mathbb{Q}` |

## Greek
`@a` \alpha · `@b` \beta · `@g` \gamma · `@G` \Gamma · `@d` \delta · `@D` \Delta · `@e` \epsilon · `:e` \varepsilon · `@z` \zeta · `@t` \theta · `@T` \Theta · `:t` \vartheta · `@i` \iota · `@k` \kappa · `@l` \lambda · `@L` \Lambda · `@s` \sigma · `@S` \Sigma · `@u` \upsilon · `@U` \Upsilon · `@o`/`ome` \omega · `@O`/`Ome` \Omega.
No prefix needed: `eta mu nu xi Xi pi Pi rho tau phi Phi chi psi Psi` → `\eta \mu …`.

## Operators and relations
| Trigger | LaTeX | Trigger | LaTeX |
|---|---|---|---|
| `+-` | `\pm` | `-+` | `\mp` |
| `xx` | `\times` | `**` | `\cdot` |
| `cdot` | `\cdot` | `...` | `\dots` |
| `===` | `\equiv` | `!=` | `\neq` |
| `>=` | `\geq` | `<=` | `\leq` |
| `>>` | `\gg` | `<<` | `\ll` |
| `simm` | `\sim` | `sim=` | `\simeq` |
| `prop` | `\propto` | `para` | `\parallel` |
| `->` | `\to` | `<->` | `\leftrightarrow` |
| `!>` | `\mapsto` | `=>` | `\implies` |
| `=<` | `\impliedby` | `nabl` | `\nabla` |
| `ooo` | `\infty` | `deg` | `\degree` |
| `o+` | `\oplus` | `ox` | `\otimes` |
| `exp`, `log`, `ln` | `\exp`, `\log`, `\ln` | `sin cos tan …` | `\sin \cos \tan …` |

## Sets and logic
| Trigger | LaTeX |
|---|---|
| `and` | `\cap` |
| `orr` | `\cup` |
| `inn` | `\in` |
| `notin` | `\not\in` |
| `\\` (two backslashes) | `\setminus` |
| `sub=` | `\subseteq` |
| `sup=` | `\supseteq` |
| `eset` | `\emptyset` |
| `set` | `\{ \}` |
| `exists` | `\exists` |

## Sums, limits, calculus
| Trigger | LaTeX |
|---|---|
| `sum` | `\sum_{i=1}^{N}` |
| `prod` | `\prod_{i=1}^{N}` |
| `lim` | `\lim_{ n \to \infty }` |
| `par` | `\frac{ \partial y }{ \partial x }` |
| `parn` | `\frac{ \partial^{n} y }{ \partial x^{n} }` |
| `ddt` | `\frac{d}{dt}` |
| `int` | `\int … \, dx` |
| `dint` | `\int_{0}^{1} … \, dx` |
| `oinf` | `\int_{0}^{\infty} … \, dx` |
| `infi` | `\int_{-\infty}^{\infty} … \, dx` |
| `oint`, `iint`, `iiint` | `\oint`, `\iint`, `\iiint` |
| `tayl` | `f(x + h) = f(x) + f'(x)h + f''(x) \frac{h^{2}}{2!} + \dots` |

## Brackets
| Trigger | LaTeX |
|---|---|
| `avg` | `\langle \rangle` |
| `norm` | `\lvert \rvert` |
| `Norm` | `\lVert \rVert` |
| `ceil`, `floor` | `\lceil \rceil`, `\lfloor \rfloor` |
| `mod` | `\| \|` |
| `lr(`, `lr[`, `lr{`, `lr\|`, `lra` | `\left( \right)`, `\left[ \right]`, `\left\{ \right\}`, `\left\| \right\|`, `\left< \right>` |

## Environments
| Trigger | LaTeX |
|---|---|
| `pmat`, `bmat`, `Bmat`, `vmat`, `Vmat` | `\begin{pmatrix} … \end{pmatrix}` (and b/B/v/V variants) |
| `matrix`, `cases`, `array` | `\begin{matrix}`, `\begin{cases}`, `\begin{array}` |
| `align` | `\begin{aligned} … \end{aligned}` |
| `iden3` | `\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}` |

Inside these environments the plugin's Tab inserts ` & ` and Enter inserts ` \\` plus a newline.

## Wrapping a selection (visual snippets)
`U` `\underbrace{ sel }_{ }` · `O` `\overbrace{ sel }^{ }` · `C` `\cancel{ sel }` · `K` `\cancelto{ }{ sel }` · `B` `\underset{ }{ sel }` · `S` `\sqrt{ sel }`. Editor command "Box current equation" → `\boxed{ … }`.

## Physics / chemistry
`kbt` `k_{B}T` · `msun` `M_{\odot}` · `bra` `\bra{ }` · `ket` `\ket{ }` · `brk` `\braket{ | }` · `pu` `\pu{ }` · `cee` `\ce{ }`.

## Worked examples from the README
- `par Tab f Tab x Tab` → `\frac{\partial f}{\partial x}`
- `dint Tab 2pi Tab sin @t Tab @t Tab` → `\int_{0}^{2\pi} \sin \theta \, d\theta`
- `xsr` → `x^{2}`
