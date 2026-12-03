# 07 — Gaps, unverified claims and open questions

Working notes. The full list is in `RESEARCH_BASE.md` section 11.

## Not publicly knowable

**The content of the undisclosed December 2026 discoveries.** Neither NSA statement identifies the algorithms, the discoverers, or the impact. Three governments and eight companies have declined to say. The book must not speculate, and must not cite a rumour as a finding.

## Gaps to close before the manuscript is written

| # | Gap | Why it matters | How to close it |
|---|---|---|---|
| 1 | **No authoritative per-enterprise migration cost figure** | The book must give readers a budget shape, not a market forecast | Build from the CFDIR QRWG cost framework (29 June 2026) and the OMB July 2024 report; derive a cost-per-termination-point model from the platform sheets |
| 2 | **RFC 10024 not opened at the RFC Editor** | It is the protocol the whole TLS story rests on | Open the RFC and cite it directly |
| 3 | **Network Solutions' PQ product status unconfirmed** | The owner named it; a wrong statement is a credibility problem | Check the product documentation directly, or state plainly that no public PQ certificate product was found |
| 4 | **No public case study of a completed regulated-bank PQ migration** | The flagship scenario has no published model to copy | Build the scenario as a labelled analytical construction from the provider architectures; say so in the text |
| 5 | **DNS, email (S/MIME, DKIM) and code signing not directly researched** | The long tail; two of the three have dated regulatory drivers | A dedicated pass: DNSSEC and DNS flag day status, S/MIME and DKIM PQ profiles, and Sigstore and signing-service state |
| 6 | **Keyfactor and DigiCert percentages are second-hand** | They are used to argue the discovery problem | Re-verify against the original studies: Keyfactor PKI and Digital Trust Report, DigiCert/Ponemon financial services study January 2025 |
| 7 | **African provider coverage thin beyond South Africa and Egypt** | The owner asked for Africa to be counted | Absence of public evidence is not absence of capability; the book should say so, and seek African national-body sources |
| 8 | **Cloudflare 2027 versus 2029 target conflict unresolved** | A provider commitment that contradicts itself | Note the conflict; ask Cloudflare, or date-stamp both and say which is later |
| 9 | **No per-platform confirmation that every service is covered** | The book must not over-claim | Re-read each provider's own PQ status page at manuscript lock and cite the service table |

## Conflicting figures to explain rather than average

- **PQC market size.** Two reports: services at USD 858.7 million (2026) rising to USD 7.85 billion by 2036 at 24.8% CAGR; the wider market at USD 0.60 billion (2026) to USD 3.80 billion (2031) at 44.5% CAGR. Different scopes. Explain both.
- **Cloudflare PQ readiness.** 70% of browser-generated traffic, 73% of human connections, 12.8% of origins, "about 15% of origins", and "over 65% of human traffic". Different measurement bases and dates. The book must state which measure it is quoting and when.
- **Q-day.** No consensus, and the NSA, the ONCD/NSA/CISA joint statement and the NCSC do not agree on severity within 48 hours. The book should present the disagreement as the finding.

## Claims that must never be repeated without their qualifier

- "Post-quantum cryptography is ready." It is ready for key exchange at the edge and not for public-web signatures.
- "The web is 70% post-quantum secure." True of browser-to-CDN traffic; not of the origin, and not of authentication.
- "NIST says 2030." NIST says deprecated after 2030 and disallowed after 2035.
- "RSA and ECC are broken." They are vulnerable to a quantum computer that does not yet exist; the December 2026 disclosures are about weaknesses in lattice mathematics, and the NSA and the joint statement disagree on immediacy.
- "Encryption is broken by AI." Anthropic's own statement is that the results do not have practical real-world consequences for today's security systems.
