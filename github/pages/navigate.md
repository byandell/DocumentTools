---
title: "Navigate Links"
parent: "Publish GitHub Pages"
grand_parent: "Share Projects with GitHub"
nav_order: 7
redirect_from:
  - /github/navigate.html
  - /github/navigate/
---

# Navigate Links

As a Just-the-Docs documentation site grows, navigation naturally drifts: `nav_order` numbers collide, renamed headings silently break `#anchor` links, scratch notes leak into the sidebar, and cross-cutting topics lose reciprocal links across folders. This guide provides a checklist and repeatable local audit to keep site navigation clean.

- [Navigation Hygiene Checklist](#navigation-hygiene-checklist)
- [Managing Cross-Cutting Topics](#managing-cross-cutting-topics)
- [Cross-Platform Documentation Hygiene (macOS & Windows)](#cross-platform-documentation-hygiene-macos--windows)
- [Local Navigation & Link Audit Script](#local-navigation--link-audit-script)
- [Prompt for Periodic AI Navigation Audits](#prompt-for-periodic-ai-navigation-audits)
- [Navigation References](#navigation-references)

---

## Navigation Hygiene Checklist

Run through these checks whenever adding, renaming, or reorganizing a page:

1. **Unique `title` and `nav_order`**:
   - Every published page must have a unique `title` (duplicate titles confuse Just-the-Docs search and `parent:` matching).
   - Sibling pages sharing the same `parent` must have distinct `nav_order` integers.
2. **Exact `parent` / `grand_parent` matching**:
   - The `parent` (and optional `grand_parent`) string must match the target folder's `README.md` `title` character-for-character.
3. **Exclude working notes**:
   - Add `nav_exclude: true` to non-published Markdown files (`AGENTS.md`, `todo.md`, `link_check_report.md`, planning drafts) so they do not clutter the sidebar.
4. **Single `# H1` per page**:
   - Use exactly one `# H1` title matching the page's purpose, followed by strict `##` and `###` subheadings.
5. **Sync `README.md` indexes**:
   - Keep the top-level `README.md` list aligned with `nav_order` (1..N), and update the parent folder's `README.md` whenever a child page is added or renamed.
6. **Proactive cross-linking & stable URLs**:
   - Check related cross-cutting pages in sibling folders and add reciprocal links rather than relying solely on the sidebar tree.
   - When consolidating overlapping topics into a flat page or 3-level subfolder, follow [Consolidating Overlapping Topics](../../AI/prompts/refactor.md#6-consolidating-overlapping-topics-flat-page-vs-subfolder).
   - Because `_config.yml` uses `permalink: pretty` and `jekyll-redirect-from`, always add `redirect_from:` in frontmatter when moving or renaming a published page, and validate cross-repo deep links with [Validate Inbound Deep Links](../../AI/prompts/check_links.md#4-validate-inbound-deep-links-automatically-scriptscheck_inbound_linkspy).

---

## Managing Cross-Cutting Topics

Just-the-Docs uses a **single-parent tree** (each page belongs to exactly one `parent`), even though real-world documentation spans multiple themes:

- **Publishing & Formatting**: [Publish GitHub Pages](README.md), [Draw Mermaid Diagrams](mermaid.md), [Deploy with GitHub Actions](actions.md), [Deploy a Serverless Interactive Website](serverless.md), [Render Math Symbols with MathJax](../../datasci/mathjax.md), and [Configure Just-the-Docs](../../AI/prompts/justthedocs.md).
- **AI Workflows & Repo Design**: [Agents and Workspace Rules](../../AI/context/agents.md), [Create and Use AI Skills](../../AI/skills/README.md), [DocumentTools Companion Skills](../../AI/skills/companion.md), [What is an AI Harness?](../../AI/tools/harness.md), and [Design a GitHub Repository](../design/README.md).

Rather than moving pages (which breaks published URLs), keep each page in its primary home folder and maintain reciprocal links in **Additional Pages** / **Related** sections—enforced via the **Proactive Cross-Linking** rule in `AGENTS.md`.

---

## Cross-Platform Documentation Hygiene (macOS & Windows)

When authoring or auditing setup guides across `DocumentTools`, avoid leaving instructions macOS-only. Follow the dual-platform style used in [Connect Box Drive to AI Workspaces](../../AI/tools/box.md) and [Render Math Symbols with MathJax](../../datasci/mathjax.md):

- **Home & Config Paths**: Pair macOS/Linux paths (`~/`, `~/Library/Application Support/...`, `~/.zshrc`) with Windows equivalents (`%USERPROFILE%`, `%APPDATA%\...`, persistent User environment variables).
- **Shell Snippets**: Pair `# macOS / Linux` (`bash`) blocks with `# Windows (PowerShell)` (`powershell`) blocks—for example, `New-Item -ItemType SymbolicLink` (noting Developer Mode or Administrator privilege), `Set-Clipboard` instead of `pbcopy`, and `winget` alongside `brew`.
- **Keyboard Shortcuts**: List both macOS and Windows/Linux bindings inline (e.g., `Cmd+Shift+P` / `Ctrl+Shift+P`, `⌘+I` / `Ctrl+I`).
- **Portable Links**: Never commit hardcoded `file:///Users/...` links; use relative Markdown links or inline code paths.
- **Quick Drift Audit**: Scan `.md` and `.qmd` sources periodically for unaddressed macOS-specific assumptions:

  ```bash
  grep -rnE '(/Users/|~/Library|/Applications|/Volumes|\bbrew\b|pbcopy|\.zshrc|ln -sf?|Cmd\s*\+|⌘)' \
    --include="*.md" --include="*.qmd" \
    --exclude-dir=.git --exclude-dir=_site --exclude-dir=.quarto --exclude-dir=site_libs --exclude-dir=docs .
  ```

---

## Local Navigation & Link Audit Script

Run this zero-dependency Ruby script from the repository root to check frontmatter validity, duplicate titles, `nav_order` collisions, unmatched parents, H1 counts, broken relative links/anchors, and orphan pages:

```bash
ruby -ryaml -rdate -rpathname -e '
def slugify(text)
  text.strip.downcase.gsub(/`/, "").gsub(/[^a-z0-9\s_-]/, "").gsub(" ", "-")
end

files = Dir.glob("**/*.md").reject { |f| f.start_with?("_site/", "docs/", ".agents/", "node_modules/") }.sort
pages, no_fm = {}, []

files.each do |f|
  c = File.read(f)
  if c =~ /\A---\r?\n(.*?)\r?\n---\r?\n/m
    fm = YAML.safe_load($1, permitted_classes: [Date]) rescue nil
    pages[f] = fm if fm.is_a?(Hash)
  else
    no_fm << f
  end
end

puts "Files: #{files.size} | With FM: #{pages.size} | No FM: #{no_fm.inspect}"

titles = Hash.new { |h, k| h[k] = [] }
pages.each { |f, fm| titles[fm["title"]] << f if fm["title"] && !fm["nav_exclude"] }
titles.select { |_, fs| fs.size > 1 }.each { |t, fs| puts "DUP TITLE #{t.inspect}: #{fs.join(", ")}" }

pages.reject { |_, fm| fm["nav_exclude"] }.each do |f, fm|
  puts "MISSING PARENT #{f} -> #{fm["parent"].inspect}" if fm["parent"] && !titles.key?(fm["parent"])
  puts "MISSING GRAND_PARENT #{f} -> #{fm["grand_parent"].inspect}" if fm["grand_parent"] && !titles.key?(fm["grand_parent"])
end

pages.reject { |_, fm| fm["nav_exclude"] }.group_by { |_, fm| [fm["grand_parent"], fm["parent"]] }.each do |k, list|
  list.group_by { |_, fm| fm["nav_order"] }.each do |o, g|
    puts "DUP NAV_ORDER #{k.inspect} = #{o}: #{g.map(&:first).join(", ")}" if o && g.size > 1
  end
end

inbound = Hash.new(0)
files.each do |f|
  next if pages[f] && pages[f]["nav_exclude"]
  p = Pathname.new(f)
  no_code = p.read.gsub(/^```.*?^```/m, "")
  h1s = no_code.scan(/^# .+/)
  puts "H1=#{h1s.size}: #{f}" if h1s.size != 1
  anchors = no_code.scan(/^(#+)\s+(.+)/).map { |_, t| slugify(t) }
  no_code.scan(/\[[^\]]+\]\(([^)]+)\)/).flatten.each do |link|
    next if link.start_with?("http://", "https://", "mailto:", "file:", "data:") || link.include?("<")
    if link.start_with?("#")
      puts "BROKEN ANCHOR #{f} -> #{link}" unless anchors.include?(link[1..])
    else
      path_part, frag = link.split("#", 2)
      next if path_part.empty?
      target = path_part.start_with?("/") ? Pathname.new(path_part.sub(%r{\A/}, "")) : (p.dirname + path_part).cleanpath
      target = (target + "README.md").exist? ? (target + "README.md") : (target + "index.md") if target.directory?
      target = target.sub_ext(".md") if !target.exist? && target.extname == ".html" && target.sub_ext(".md").exist?
      if !target.exist?
        puts "BROKEN FILE #{f} -> #{link}"
      else
        inbound[target.to_s] += 1 if target.extname == ".md" && target.to_s != f
        if frag && target.file? && target.extname == ".md"
          t_anchors = target.read.gsub(/^```.*?^```/m, "").scan(/^#+\s+(.+)/).flatten.map { |t| slugify(t) }
          puts "BROKEN TARGET ANCHOR #{f} -> #{link}" unless t_anchors.include?(frag)
        end
      end
    end
  end
end

pages.reject { |f, fm| fm["nav_exclude"] || f == "README.md" || inbound[f] > 0 }.each do |f, _|
  puts "ORPHAN (0 inbound links): #{f}"
end
'
```

For external HTTP/HTTPS link auditing, see [Check External Links](../../AI/prompts/check_links.md).

---

## Prompt for Periodic AI Navigation Audits

> Run the local navigation and link audit script in [github/pages/navigate.md](navigate.md). Report duplicate titles, `nav_order` collisions, unmatched parents, missing `nav_exclude` flags, H1 violations, broken internal links/anchors, orphan pages, and any new macOS-only instructions lacking Windows equivalents. Group findings into a prioritized cleanup plan before editing files.

*Indexed in [Triage Prompts to Skills](../../AI/prompts/triage.md#documentation--publishing).*

---

## Navigation References

- [Publish GitHub Pages](README.md)
- [Design a GitHub Repository](../design/README.md)
- [Move or Rename a GitHub Repo](../move/README.md)
- [Configure Just-the-Docs](../../AI/prompts/justthedocs.md)
- [Check External Links](../../AI/prompts/check_links.md)
- [Refactor Documentation](../../AI/prompts/refactor.md)
- [Agents and Workspace Rules](../../AI/context/agents.md)
