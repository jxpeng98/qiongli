# K4 · Produce a Beamer defense or conference deck

Use the approved slide specification. Build only the requested backend under
`RESEARCH/[topic]/presentation/beamer/`. Reuse the local class, theme,
fonts and engine when suitable. Keep the shared, verified bibliography at
`RESEARCH/[topic]/presentation/slides.bib`. Obtain authorization for any
dependency installation, new external asset or publication.

## Source and evidence

In `slides.tex`, set aspect ratio and theme for the actual venue. For a
BibLaTeX deck, load the existing options and use
`\addbibresource{../slides.bib}`, cite real keys and render the bibliography
in a frame with `allowframebreaks`. Keep diagrams and figures local. Check that
the configured engine and fonts support the language and math notation.

Give each frame a conclusion or question. Put the supporting figure, equation,
excerpt or compact booktabs table next to its source. Label units, sample and
uncertainty. Use overlays only when the reveal changes the explanation.
Prefer stable layout across overlays. Verify the final static handout retains
all qualifications. Keep speaker notes separate from audience pages.

## Build and inspect

Run the project's existing build from the deck directory. If configured for
Biber, the sequence is LaTeX engine → Biber on `slides` → engine twice. Check
exit status, unresolved citations, missing glyphs, overfull boxes and missing
files. Inspect the rendered PDF for cutoffs, unreadable axes, contrast and
overlay order. Record the actual command, engine, output and checks. If blocked,
deliver the sources and list the unmet prerequisites without claiming a build.
