---
title: "Render Math Symbols with MathJax"
parent: "Data Sciences"
nav_order: 7
math: mathjax
redirect_from:
  - /datasci/mathjax.html
---

# Render Math Symbols with MathJax

[MathJax](https://www.mathjax.org/) renders mathematical formulae in Markdown files based on the TeX/[LaTeX](https://www.latex-project.org/) typesetting system created by [Donald Knuth](https://www-cs-faculty.stanford.edu/~knuth/).

Both MathJax and KaTeX are JavaScript libraries that render LaTeX math in the browser,
but they behave slightly differently: Antigravity's built-in Markdown preview uses
[**KaTeX**](https://katex.org/)
(fast and lightweight, covering the core LaTeX subset), while GitHub renders Markdown math using a security-hardened
[**MathJax**](https://www.mathjax.org/)
engine. To have math render reliably in both places, stick to standard `$inline$` and `$$block$$` delimiters and avoid engine-specific macros.

- [Shared Syntax That Works in Both Places](#shared-syntax-that-works-in-both-places)
- [Ensure MathJax Preview and Published Form Agree](#ensure-mathjax-preview-and-published-form-agree)
- [Enabling MathJax on GitHub Pages (Just-the-Docs)](#enabling-mathjax-on-github-pages-just-the-docs)
- [Configuring Antigravity's AI Agent for GitHub-Safe Math](#configuring-antigravitys-ai-agent-for-github-safe-math)
- [MathJax References](#mathjax-references)

---

## Shared Syntax That Works in Both Places

Follow GitHub's Markdown math conventions alongside VS Code's Markdown parser rules so `.md` files render cleanly in both environments without edits:

| Math Type | Syntax | Rendered | Formatting Rules & Quirks |
| :--- | :--- | :--- | :--- |
| **Inline Math** | `$E = mc^2$` | $E = mc^2$ | Leave no space immediately after the opening `$` or before the closing `$`, and do not place a digit immediately after the closing `$`. |
| **Display / Block Math** | `$$` on separate lines | *(see block below)* | Place `$$` on its own separate lines above and below the expression so both GitHub and Antigravity parse it as a centered block. |
| **Literal Dollar Signs** | `\$100` | \$100 | Always backslash-escape currency or literal `$` signs in paragraphs containing math, or two unescaped `$` signs will swallow the text between them. |
| **Underscores & Asterisks** | `$x\_1$` or `$\text{var\_name}$` | $x\_1$ or $\text{var\_name}$ | GitHub's Markdown parser runs before MathJax. Multiple underscores (`_`) or asterisks (`*`) inside a single inline expression can accidentally trigger Markdown italics/bold and break the equation unless escaped. |

Example display math block:

```markdown
$$
\int_0^\infty e^{-x^2}\,dx = \frac{\sqrt{\pi}}{2}
$$
```

Which renders as:

$$
\int_0^\infty e^{-x^2}\,dx = \frac{\sqrt{\pi}}{2}
$$

---

## Ensure MathJax Preview and Published Form Agree

Because Antigravity previews Markdown with **KaTeX** while GitHub publishes it with **MathJax**, keeping the two in sync comes down to sticking to shared defaults—with optional IDE extensions only if you need them.

### Recommended Default (No Extensions Needed)

- **Use standard `$...$` and `$$` blocks**: Plain `$...$` for inline math and newline-delimited `$$` blocks for display math work out of the box in both Antigravity (KaTeX) and GitHub (MathJax).
- **Avoid custom local macros**: Even if you configure custom macros in local editor settings (such as `markdown.math.macros`), GitHub's hosted Markdown renderer strips custom configurations and runs a restricted MathJax environment. Define macros directly inside an equation block (e.g., `\newcommand`) only if supported, or write out standard LaTeX commands.

### Troubleshooting Pandoc / Google Docs Exports (`\$...\$`)

Exporting a document from Google Docs or Word via Pandoc often escapes every dollar sign and LaTeX operator—producing text like `\$p \< 0.05\$`, `\$\\log\_2\\text{FC} \= \+0.43\$`, or `\$\sim 47\\\$`. Because `\$` tells Markdown to render a literal dollar sign, **neither Antigravity (KaTeX) nor GitHub (MathJax)** will render those expressions as math until you:

- Un-escape the delimiters (`\$...\$` → `$...$`) and double-escaped commands (`\\log\_2\\text{FC}` → `\log_2\text{FC}`).
- Un-escape math operators (`\<`, `\=`, `\+`, `\-` → `<`, `=`, `+`, `-`) and fix mangled percent signs (`\\\$` → `\%$`).
- Check for leftover escaped math with `grep -rn '\\\$' *.md`.

### Why GitHub Offers Dollar-Backtick Syntax (`` $`...`$ `` and ```` ```math ````)

You do **not** need dollar-backtick syntax for most math. GitHub added `` $`...`$ `` and fenced ```` ```math ```` blocks to solve one specific problem: **GitHub's Markdown parser runs before MathJax**. In plain Markdown, pairs of `_` or `*` mean *italics*, and `\` acts as an escape character—so an inline expression like `$a_1 + a_2$` or `$x*y + z*w$` can have `_1 + a_` turned into italics (`<em>1 + a</em>`) before MathJax ever sees it.

Wrapping the math in backticks (`` $`a_1 + a_2`$ ``) tells Markdown to treat the inside as raw literal text so `_`, `*`, and `\` reach MathJax untouched. GitHub supports this natively across every repository (no GitHub repo settings required), but Antigravity's default KaTeX preview displays `` $`...`$ `` as plain code unless an extension is installed. If you prefer zero extra extensions, stick with plain `$...$` (escaping tricky characters) or move complex expressions into `$$` blocks.

### Optional Antigravity IDE Extensions

Install an extension only if you run into one of these two cases:

- **To preview GitHub's `` $`...`$ `` and ```` ```math ```` syntax locally**: Install [Markdown+Math (`goessner.mdmath`)](https://github.com/goessner/mdmath) in Antigravity IDE and configure it once globally: open Antigravity Settings (`Cmd+,` on macOS / `Ctrl+,` on Windows/Linux), select the **User** tab (not **Workspace**), and set **Mdmath: Delimiters** to `gitlab` (or add `"mdmath.delimiters": "gitlab"` to your user `settings.json`). Selecting **User** applies the setting across all local repositories.
- **To replace KaTeX with MathJax in local previews**: Only if you write advanced LaTeX that KaTeX does not support, install *Markdown Preview Enhanced* (`shd101wyy.markdown-preview-enhanced`), then open Antigravity **User** Settings (`Cmd+,` / `Ctrl+,`) and change `Markdown-preview-enhanced: Math Rendering Option` from `KaTeX` to `MathJax`.

---

## Enabling MathJax on GitHub Pages (Just-the-Docs)

While **GitHub.com** renders MathJax automatically when you view a `.md` file inside a repository, **GitHub Pages** sites built with Jekyll and the Just-the-Docs theme (see [Configure Just-the-Docs](../AI/prompts/justthedocs.md)) do **not** bundle MathJax by default. Without loading MathJax in the page `<head>`, published HTML shows raw `$...$` and `$$...$$` text.

To enable MathJax on a Just-the-Docs site:

1. **Create `_includes/head_custom.html`** in the repository root to load MathJax v3 conditionally (with single-`$` support and `processEscapes: true` so `\$100` stays literal):

{% raw %}
```html
{% assign math = page.math | default: layout.math | default: site.math %}
{% if math == "mathjax" %}
<script>
  window.MathJax = {
    tex: {
      inlineMath: [['$', '$'], ['\\(', '\\)']],
      displayMath: [['$$', '$$'], ['\\[', '\\]']],
      processEscapes: true
    }
  };
</script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
{% endif %}
```
{% endraw %}

2. **Opt in per page (recommended) or site-wide**:
   - **Per page**: Add `math: mathjax` to the YAML frontmatter of any page containing equations (as on this page). This avoids loading MathJax on pages without math and prevents stray `$` currency signs on other pages from being parsed as equations.
   - **Site-wide**: Add `math: mathjax` to `_config.yml` if you want MathJax active across every page.

---

## Configuring Antigravity's AI Agent for GitHub-Safe Math

When asking Antigravity's agent to write or edit `.md` files for your repository, add a rule to your workspace `AGENTS.md` or global `~/.agents/AGENTS.md` file (see [Agents and Workspace Rules](../AI/context/agents.md) for how User-level and Project-level rules cascade):

> When writing math in Markdown files, always use single `$` (with no inner padding spaces) for inline math and newline-delimited `$$` blocks for display math. Un-escape Pandoc/Google Docs `\$...\$` exports, escape underscores inside inline math only when needed so GitHub's Markdown parser does not treat them as italics, and avoid non-standard LaTeX packages.

---

## MathJax References

- [MathJax](https://www.mathjax.org/)
- [Donald Knuth (Stanford CS)](https://www-cs-faculty.stanford.edu/~knuth/)
- [LaTeX Project](https://www.latex-project.org/)
- [GitHub Docs: Writing Mathematical Expressions](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions)
- [KaTeX for VS Code (`microsoft/vscode-markdown-it-katex`)](https://github.com/microsoft/vscode-markdown-it-katex)
- [Markdown+Math (`goessner/mdmath`)](https://github.com/goessner/mdmath)
- [Markdown Preview Enhanced: Math Rendering](https://github.com/shd101wyy/markdown-preview-enhanced/blob/master/docs/math.md)
- [Nico Schlömer: Math on GitHub](https://nschloe.github.io/2022/05/20/math-on-github.html)
- [MarkdownTools: Markdown Math Expressions Complete Guide](https://www.markdowntools.com/blog/markdown-math-expressions-complete-guide)
- [Reddit r/LaTeX: VS Code / JupyterLab Markdown Math to GitHub](https://www.reddit.com/r/LaTeX/comments/1n83q54/vscjupyter_lab_markdown_math_latex_to_githubcom/)
- [VS Code Issue #342318 (Markdown Math Macros)](https://github.com/microsoft/vscode/issues/342318)
- [Antigravity IDE KaTeX / Markdown Reference](https://github.com/asgeirtj/system_prompts_leaks/blob/main/Google/antigravity/antigravity-ide.md)
- [Configuring Workspace `.agents/AGENTS.md` in Antigravity (YouTube)](https://www.youtube.com/watch?v=j8wdu5VTozs&vl=en&t=98)
