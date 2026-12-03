# The chapter brief

Every technical chapter in this book is written to the same contract. This
file is that contract. Read it, read `chapters/ch03.tex` as the model, and
write to the pattern.

## Where the file goes

`book/source/chapters/chNN.tex`, with `NN` zero-padded to two digits.
Chapter files are included by `book/source/body.tex` in order. Write only
the chapter: no `\documentclass`, no `\begin{document}`, no preamble.

## The skeleton

```latex
\chapter{The Title}
\label{ch:short-name}

One sentence, in ordinary words, saying what this is. No jargon, no acronym
before it has been explained.

\begin{scopebox}{Scope}
What this chapter deliberately does not cover, so the reader knows where the
boundary is.
\end{scopebox}

\section{First section}

Prose. Short sentences. Paragraphs of at most five lines.

\begin{workedbox}{Worked example: ...}
A concrete artefact taken all the way through. Bytes, fields, commands,
outputs.
\end{workedbox}

\begin{keytakeaways}
\item Four to six findings.
\end{keytakeaways}

\newpage
```

## The six clarity notes

Use the box environments the preamble defines. A note is not commentary; it
is an instruction to the reader.

| Box | Use it for | Placement |
|---|---|---|
| `scopebox` | what this chapter does not cover | at the top, after the opening sentence |
| `trapbox` | a step that can break a system | immediately **before** the step |
| `measurebox` | how to prove a step worked | immediately after the step |
| `contextbox` | why an apparently minor detail matters later | beside the detail |
| `evidencebox` | a claim that is vendor-reported, forecast or second-hand | beside the claim |
| `workedbox` | the worked example | wherever the example sits |

`takeaway` and `mythbox` are also available. `keytakeaways` is the standard
closing block.

## The rules that make a chapter acceptable

1. **No ambiguity.** One recommended path, not a menu. Every configuration
   value is given: the field, the value, and the check. Every command shows
   what success looks like and what failure looks like. Every step carries a
   blast radius and a reversal. Where the public record does not settle a
   question, the chapter says so, names the working group that will settle
   it, and gives a default. It never ends a step with a request to check
   with a vendor or to apply a risk appetite.
2. **Every complex term is explained.** Plain meaning first, the formal term
   in brackets at first use. Never undefined. `references/glossary.md` is the
   contract; add any new term to it.
3. **Examples first.** Every concept is taught by a concrete artefact before
   the general statement. At least one worked example and at least one note
   in every chapter.
4. **Clarity notes** as above.
5. **Nothing guessed.** Every claim carries a source and a date, in prose
   or in a note. Numbers are cross-checked against two independent sources,
   or marked as single-source. Where the record is silent, the chapter says
   so and gives a default.

## Table rules

Tables use `tabularx` inside a `table` float, with `\small` or
`\footnotesize`. The preamble defines the column types `L{width}` (ragged
right paragraph column) and `C{width}` (centred). Three columns is the
usual maximum. A table must fit the 4.6 inch measure of the 6 x 9 trim.

```latex
\begin{table}[htbp]
\centering
\caption{What the table is.}
\label{tab:short-name}
\small
\begin{tabularx}{\textwidth}{L{0.20\textwidth} L{0.22\textwidth} X}
\toprule
Column one & Column two & Column three \\
\midrule
A value & Another value & The explanation \\
\bottomrule
\end{tabularx}
\end{table}
```

## Figures

A figure may be referenced by `\figref{fig:label}`. If the figure file does
not exist yet, use the guarded form so the build still works:

```latex
\begin{figure}[htbp]
\centering
\IfFileExists{../figures/fig_name.pdf}{\includegraphics[width=\textwidth]{../figures/fig_name.pdf}}{\fbox{\parbox[c][2.0in][c]{0.94\textwidth}{\centering\color{txtdim}\textit{One line naming the figure.}}}}
\caption{What the reader should take from it.\label{fig:name}}
\end{figure}
```

## Index entries

Mark the first substantive mention of each important term with `\idx{}`:

```latex
A \idx{key encapsulation mechanism} (KEM) is ...
```

## Before you finish

Run the gate. It must pass with no output other than `LINT OK`:

    cd book && python3 build/lint_tex.py --fix

Then check that the file compiles in the manuscript:

    cd book/source && xelatex -interaction=nonstopmode main.tex

A chapter is not finished until the lint gate passes and the manuscript
builds with zero errors.

## Length

Between 1,400 and 2,200 words of prose. A short chapter that is complete beats
a long one that pads. Every chapter carries at least one table or one
worked example.