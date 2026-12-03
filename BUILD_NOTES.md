# Build notes — The PQC Survival Guide

## Identity

| Field | Value |
|---|---|
| Title | The PQC Survival Guide |
| Subtitle | A practical, provider-specific, region-aware guide to migrating an enterprise from classical to post-quantum cryptography |
| Author | Gerald Enrique Nelson Mc Kenzie |
| Publisher | Tico Internet LLC |
| Edition | 2026 First Edition |
| Licence | Apache License 2.0 |
| Repository | github.com/lordxmen2k/PQC-Survival-Guide |
| DOI | 10.5281/zenodo.24787405 |

## What lives where

| Path | Contents | Gate |
|---|---|---|
| `research/RESEARCH_BASE.md` | The researched facts with sources and dates | Reviewed each cycle |
| `research/01..07` | Working notes by topic | Reviewed each cycle |
| `research/source_ledger.md` | Source-by-source ledger with evidence class | `tools/check_scenarios.py` |
| `scenarios/deployment/` | Procedures by deployment shape | `tools/check_scenarios.py` |
| `scenarios/organisation/` | Procedures by organisation type and size | `tools/check_scenarios.py` |
| `examples/` | Worked examples, run end to end | `tools/check_scenarios.py` |
| `platform/` | Per-provider reference sheets | `tools/check_scenarios.py` |
| `references/` | Glossary, terminology, deadlines, vendor index | `tools/check_scenarios.py` |
| `book/` | LaTeX manuscript and build | `book/build/verify.py` |

## The editorial rules

These decide whether a chapter is acceptable. They are enforced mechanically where they can be.

### Rule 1 — No ambiguity, no guessing by the reader

Every instruction is determinate.

- One recommended path, not a menu. Where alternatives exist, name the one to use, say why, and state the condition under which the other becomes correct.
- Every configuration value is given: the field, the value, the check.
- Every command shows what success looks like and what failure looks like.
- Every step carries a blast radius and a reversal.
- Where the public record does not determine the answer, the book does not ask the reader to decide. It says the standard is not final, names the working group that will settle it, and gives a default the reader can use meanwhile.
- No step ends with a request to check with a vendor or to apply a risk appetite.
- No step depends on information the reader has not been given.

### Rule 2 — Every complex term is explained

Plain meaning first, formal term in brackets, at first use. Never undefined. The glossary in `references/glossary.md` is the contract; `references/terminology-schedule.md` is the working list of terms and the chapter each must first appear in.

### Rule 3 — Examples first

Every concept is taught by a concrete artefact before the general statement. Three registers:

- **Worked examples** — one artefact taken all the way through, with bytes, fields and outputs.
- **Scenario walk-throughs** — a stated starting position to a stated ending position, including what goes wrong.
- **Comparative examples** — the same question asked of two or three platforms side by side.

Every chapter carries at least one example and at least one note.

### Rule 4 — Clarity notes

| Note type | What it does |
|---|---|
| Orientation | Why this part exists and what the reader can do afterwards |
| Trap | A step that can break something — placed **before** the step |
| Measurement | How to prove the step worked |
| Context | Why an apparently minor detail matters later |
| Scope | What this chapter deliberately does not cover |
| Evidence | A claim marked vendor-reported, forecast, or second-hand |

### Rule 5 — Nothing guessed

Every claim carries a source and a date. Numbers are cross-checked against two independent sources, or marked as single-source. Where the record is silent, the book says so.

## The chapter plan, as revised (3 December 2026)

The original blueprint in `research/RESEARCH_BASE.md` section 12 listed 26 chapters.
The manuscript as written has 28. The revision was made in writing before the
extra chapters were written, and the mapping is recorded here.

| Original plan | As written | Why |
|---|---|---|
| 16. Scenario 1, one nginx server | 16 | unchanged |
| 17. Scenario 2, containers, Kubernetes and the mesh | 17 | unchanged |
| 18. Scenario 3, the regulated multi-VPC bank | 18 | unchanged |
| 19. The long tail: IPsec, BGP and RPKI, DNS, email, code signing, data at rest, IAM | 19 and 20 | Split. Chapter 19 is branch offices and remote access, which is a deployment shape with its own mechanics. Chapter 20 is devices, IoT and embedded, where the crypto lives in firmware and cannot be changed quickly. The protocol long tail stays where it belongs, in the appliance chapter and the certificate chapter. |
| 20. Discovery | 21 | Renumbered only |
| 21. The CBOM | 22 | Renumbered only |
| 22. Sequencing | 23 | Renumbered only |
| 23. Crypto agility | 24 | Renumbered only |
| 24. The vendor map by job | 25 | Renumbered only |
| 25. Risk, cost and the board brief | 26 and 27 | Split. Chapter 26 is programmes by organisation type, which the scenario ladder needs as a chapter of its own rather than as five appendices. Chapter 27 is risk, cost and the board. |
| 26. What to do in the next 30, 90 and 365 days | 28 | Renumbered only |
| Appendices | Glossary, references, further reading, colophon, index | The appendices are back matter rather than numbered chapters, which is the normal shape for a field manual. |

Nothing in the original plan was dropped. The two splits exist because a
deployment shape with its own mechanics and an organisation shape with its own
binding constraint each need a chapter of their own; the research base
already carried the material for both.

## The chapter template

Every technical chapter follows this order:

1. What this is, in one sentence, in ordinary words.
2. Why it matters to you, and what happens if you ignore it.
3. What the current state is, with the date and the source.
4. The steps, numbered, with the exact command or field, and success and failure output.
5. What this does not cover.
6. The trap, if there is one, placed before the step that causes it.
7. A note, if the reader needs one at this point.

## The verification gates

- `tools/check_scenarios.py` — every scenario has an entry condition, numbered steps, a verification step, a trap note and a scope note; no banned hedging language; every referenced file exists; every platform sheet covers the services it claims to.
- `book/build/verify.py` — the manuscript gates, once the manuscript exists.

## Build environment

Python 3 for the checkers. XeLaTeX, makeindex and Python 3 with matplotlib and Pillow for the manuscript. No biblatex, biber, latexmk or tectonic: the reference list is typeset directly.
