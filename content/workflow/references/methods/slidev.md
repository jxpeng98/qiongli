# K3 · Produce a Slidev defense or conference deck

Use the approved slide specification. Prepare only the requested backend under
`RESEARCH/[topic]/presentation/slidev/`. Reuse its package manifest, lockfile,
theme and export commands. Confirm available layouts and components before
using theme-specific features. Do not install tools, fetch assets or publish
without authorization.

## Source and evidence

Use `slides.md` as the entry file. Set the approved title, authors, language,
theme and aspect ratio in the initial frontmatter. Separate slides with
`---`. Use one evidence-backed point per slide. For a comparison, align units,
populations and uncertainty across columns. Store local figures under
`public/figures/` and check the rendered paths. Include source locators and
notes for technical slides.

Keep the verified bibliography at `RESEARCH/[topic]/presentation/slides.bib`.
Resolve it relative to the deck directory. Use citation components only if
the installed theme handles them. Otherwise render readable source labels and
a references slide. Check that all visible citations match real keys and that
no placeholder claims or example data remain.

## Preview and export

Run the configured preview and export commands in the deck directory. Check
equations, images, fonts, color contrast, line wrapping and references in the
actual target format. Verify click reveals and hidden slides in the static PDF.
Record the theme, command and inspected output. Report missing browser or build
dependencies explicitly. Separate delivery of sources from successful export.
