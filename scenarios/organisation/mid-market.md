# Scenario — Mid-market enterprise

**Profile.** Fifty to two thousand staff. A small security team, usually two to five people. Several public-facing applications, a mix of cloud and on-premises, an internal PKI for services, a supply chain of SaaS vendors, and a board that has started asking questions.


## 1. What this is, in ordinary words

The encryption your applications and your customers rely on was designed to be unbreakable by the computers of the 1980s. It still is. A post-quantum change means using encryption that would also survive a computer built for the 2040s, before one exists, and doing it without stopping your business.

## 2. Why it matters to you

- **Your customers data has a shelf life.** If you hold customer personal data and it must stay confidential for ten years, you have a ten-year problem on exactly the same clock as a bank, whether or not you think of yourself as one.
- **Your suppliers are changing underneath you.** The large platforms turned on hybrid post-quantum key agreement by default across 2025 and 2026. Your suppliers will change their contracts, and you want to be the customer who already knows how to consume post-quantum rather than the one who has to respond to a support ticket.
- **Your certificate renewal is about to get much more frequent.** From 15 March 2027, publicly trusted certificates are reissued five times a year. If you have no automated renewal, that is a larger operational change than the cryptography itself.
## The honest scoping

You are at the point where a migration programme is worth running and a migration service is not worth buying. Your two scarcest resources are security-team hours and your ability to change things that other teams own.

The programme that fits: **inventory, hybrid at the edge, then your own code**. Skip the private CA work unless you already run one.

> **Note — the constraint is not budget, it is change.** A mid-market organisation can usually find money for this. What it cannot usually find is the authority to change a build pipeline owned by another department. The programme that succeeds finds the smallest set of changes with the largest coverage — usually the edge — and treats everything else as a proposal rather than a project.

## 4. The steps

### Step 1 — Build the inventory in three days

Not a CBOM. A spreadsheet with four columns: the system, where its cryptography is, who owns it, and how long the data it holds must stay secret. Start from the four lists in `examples/cbom-inventory-build.md`.

### Step 2 — Turn on hybrid key agreement at the edge

Follow `scenarios/deployment/single-host-web.md` for each web property, and the provider sheet in `platform/` for anything on a managed cloud. Most estates reach 80% coverage in a week, because the edge is where the cryptography actually happens.

### Step 3 — Turn on the measurement the same week

The platforms record the negotiated group in their logs. Produce the number before you claim progress: AWS in CloudTrail, Google in load balancer logs, Azure in Application Gateway and Front Door access logs, Cloudflare in Logpush. If you cannot measure it, you cannot evidence it.

### Step 4 — Count the hardcoded algorithms in your own code

Search your repositories for algorithm names and key-size literals. Every hit is a place where the algorithm is fixed at build time. You are not migrating them now. You are counting them, because the count is the argument for agility.

### Step 5 — Ask the suppliers in writing, and keep the dates

Who terminates TLS for us, when will that be post-quantum, and what do we need to change? Ask your CDN, your mail provider, your file sharing, your payment processor, your payroll provider, your accounting software, and your customer-support tooling.

### Step 6 — Put the right question to the board

Not are we quantum-safe, but how long must our most sensitive data stay confidential, and have we changed the cryptography protecting it? The first question has no answer. The second has a date.

## 5. What this does not cover

- **A managed PQC migration service.** At this size the discovery tooling is cheap and the advisory work is three months of one person time. The economics only work above roughly a thousand engineers.
- **A private PQ certificate authority.** You do not have the PKI to migrate, and the public web is not ready for it.
- **Quantum key distribution.** Wrong tool, wrong problem.

## 6. The trap and what to watch

- **Your acquirer and your bank regulator.** PCI DSS is already binding and the EU roadmap names finance.
- **Certificate lifetimes.** From 15 March 2026 your certificates are reissued twice a year; from 15 March 2027, five times a year. If you have no automated renewal, that alone is a project.
- **Your next platform migration.** It is the cheapest moment in a decade to move onto a stack that has post-quantum at the edge.
- **Your acquisitions and suppliers.** If you buy other companies, their cryptography is now yours.

## 7. The measurement

Three numbers, reported weekly:

- **Hybrid key adoption at the edge**, from platform telemetry, as a percentage of connections.
- **Inventory coverage**, as a percentage of systems with a named owner and a data lifetime.
- **Hardcoded algorithm count**, from the code scan, trending down.
