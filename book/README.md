# The manuscript

This directory holds the book itself, ready for the chapters.

## Structure

    source/
      preamble.tex      identity, design tokens, page furniture
      frontmatter.tex   half title, title page, copyright, preface, how to use
      main.tex          the master file
      body.tex          the parts and chapters
      backmatter.tex    conclusion, glossary, references, further reading, index
      chapters/         ch01.tex .. chNN.tex
    build/             figure, index and verification scripts
    figures/           the book figures
    output/            the finished PDF

## The chapter plan

The full blueprint, with the evidence behind each chapter, is in `research/RESEARCH_BASE.md` section 12.

| Part | Chapters | Content |
|---|---|---|
| I — What changed | 1 to 4 | The week that changed the urgency; quantum versus AI; the data-lifetime arithmetic; what the authorities actually require |
| II — The state of the art, platform by platform | 5 to 15 | The standards; AWS; Microsoft and Azure; Google Cloud; Oracle; Cloudflare; the managed-edge tier; the appliance tier; the certificate authorities; the hardware tier; the regional map |
| III — The scenarios | 16 to 19 | One nginx server; containers, Kubernetes and the mesh; the regulated multi-VPC estate; the long tail |
| IV — The programme | 20 to 26 | Discovery; the CBOM; sequencing; crypto agility; the vendor map by job; risk, cost and the board; the next 30, 90 and 365 days |

The scenario library, the worked examples and the platform sheets already written in this repository are the chapter drafts in all but name. The manuscript will be assembled from them.

## The DOI

`preamble.tex` carries a placeholder. It is replaced with the minted DOI when the Zenodo record is created, and it is the only place the DOI appears in the build.

## Building

    ./build.sh

The build script, the verification gates and the figure generator follow the same pattern as the companion volumes, and the reference list is typeset directly rather than through a bibliography tool.
