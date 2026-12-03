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
| I — What changed | 1 to 4 | The week the urgency arrived; quantum versus AI; the arithmetic that sets the deadline; what the authorities actually require |
| II — The state of the art, platform by platform | 5 to 15 | The standards in one page; AWS; Microsoft and Azure; Google Cloud; Oracle Cloud; Cloudflare and the measurement it gives you; the managed edge tier; the network appliance tier; the certificate authorities; the hardware tier; the regional map |
| III — The scenarios | 16 to 20 | One nginx server; containers, Kubernetes and the mesh; the regulated multi-VPC estate; branch and remote access; devices, IoT and embedded |
| IV — The programme | 21 to 28 | Discovery; the cryptographic bill of materials; sequencing; crypto agility; the vendor map by job; programmes by organisation type; risk, cost and the board; the next 30, 90 and 365 days |

The scenario library, the worked examples and the platform sheets already written in this repository were the chapter drafts in all but name. The manuscript is now assembled from them, and the chapter count is 28. See `../BUILD_NOTES.md` for the dated revision to the original plan.

## The DOI

The DOI is `10.5281/zenodo.24787405`. It is carried in exactly seven places in this work:

| # | Placement |
|---|---|
| 1 | `source/preamble.tex`, the single LaTeX definition |
| 2 | The copyright page in `source/frontmatter.tex` |
| 3 | The colophon in `source/backmatter.tex` |
| 4 | The cover artwork, `source/cover_front.tex` and `source/cover_back.tex` |
| 5 | `ZENODO_METADATA.md` |
| 6 | `README.md` |
| 7 | `research/source_ledger.md` |

The build checks all seven. See `build/verify.py`.

## Building

    ./build.sh

The build script, the verification gates and the figure generator follow the same pattern as the companion volumes, and the reference list is typeset directly rather than through a bibliography tool.
