# Scenarios — the migration matrix

Every procedure in this library follows the same seven-part template, and every one of them is written so that a reader with no cryptography background can carry it out and a reader who has the background can check the reasoning.

| Part | What it contains |
|---|---|
| 1. What this is, in ordinary words | One paragraph, no jargon |
| 2. Why it matters to you | What happens if you ignore it |
| 3. Where the state of play is | With dates and sources |
| 4. The steps | Numbered, with commands, and what success and failure look like |
| 5. What this does not cover | Stated explicitly |
| 6. The trap | Placed *before* the step that causes it |
| 7. The measurement | How to prove it worked |

## Find your scenario

### By deployment shape — what you are running today

| Scenario | You have | Start here |
|---|---|---|
| [Single host web server](deployment/single-host-web.md) | One Linux VM running nginx |  |
| [Container and Kubernetes platform](deployment/container-platform.md) | Docker, Kubernetes, a service mesh |  |
| [Multi-VPC multi-cloud estate](deployment/multi-vpc-multicloud.md) | Several cloud accounts, private networks, an internal PKI |  |
| [Branch and remote access](deployment/branch-and-remote-access.md) | VPN concentrators, SD-WAN, remote worker access |  |
| [IoT and embedded estate](deployment/iot-and-embedded.md) | Devices that cannot be updated |  |

### By organisation type and size — who is asking

| Scenario | You are | Start here |
|---|---|---|
| [Small business](organisation/small-business.md) | Under 50 staff, no security team, outsourced IT |  |
| [Mid-market enterprise](organisation/mid-market.md) | 50 to 2,000 staff, a small security team |  |
| [Regulated financial institution](organisation/regulated-financial-institution.md) | A bank, insurer, or payment institution under DORA and PCI DSS |  |
| [Critical infrastructure operator](organisation/critical-infrastructure.md) | Energy, water, health, transport |  |
| [Public sector](organisation/public-sector.md) | A government department or agency |  |

## The three-phase programme every scenario follows

1. **Inventory** — find out where your cryptography is. Nothing else can start without this, and it is the phase almost every organisation skips.
2. **Hybrid at the edge** — turn on post-quantum key agreement where you already terminate TLS. This is configuration, not procurement, and it is where the quick win is.
3. **Certificates and the application layer** — the slow part. Migrate the chain root-first, then the code.

Then, for anything that cannot move: **gates** — a PQ gateway, or a compensating control, or a signed risk acceptance with a named owner.

## The two facts that decide your timeline

- **The deadline comes from data lifetime.** If your most sensitive data must stay secret for ten years, you have a ten-year problem whatever the quantum timeline is. Find out how long your data must stay secret before you plan anything.
- **The edge is done, the origin is not.** Every browser and every major CDN already negotiates post-quantum key agreement by default. About 13% of origin servers support it. That gap, plus your own code, is the whole remaining workload.

## A note on the difference between key exchange and signatures

Post-quantum **key agreement** is available now, in production, in every major platform, and is enabled by default at every major CDN. Post-quantum **signatures** are not. A hybrid key exchange protects the channel; it says nothing about who is on the other end of it.

Most organisations that think they have migrated have done the first and not the second. Work out which one you have done before you report progress to anybody.

## Before anything else: the ninety-day triage

Regardless of which scenario you are in, these four things come first, in this order.

1. **Name a person.** One accountable owner for the programme. EO 14412 requires exactly this of US federal agencies, and the mechanism works anywhere.
2. **Write down how long your most sensitive data must stay secret.** Ten years? Thirty? This is the x in the arithmetic and everything else follows from it.
3. **Find out which of your systems are high impact.** Under EO 14412 that means a FIPS 199 impact value of high for confidentiality, integrity or availability. It is a testable threshold, and it is free to check.
4. **Turn on hybrid key agreement at one edge you already own.** CloudFront, Front Door, GFE and Cloudflare are on by default. ALB, NLB, Application Gateway and Google load balancers need one policy. It takes an hour and it is measurable.
