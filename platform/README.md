# Platform reference sheets

One sheet per provider. Each answers the same six questions, in the same order, so that two sheets can be read side by side.

1. **What is already on by default** — the part you get for free.
2. **What is opt-in** — the part you have to turn on, and where.
3. **What is still classical** — the part that is your problem, and it is usually bigger than people expect.
4. **How you measure it** — the field, the log, the query.
5. **The trap** — the thing that bites.
6. **Where to look next** — the primary document.

| Sheet | Provider | The headline |
|---|---|---|
| [aws.md](aws.md) | Amazon Web Services | Edge is on by default; the API Gateway egress hop is not, and is still TLS 1.2 |
| [azure.md](azure.md) | Microsoft and Azure | The most aggressive roadmap of the three, and the one with the most on-by-default-disabled behaviour |
| [google-cloud.md](google-cloud.md) | Google Cloud | The only provider with a dated, domain-structured roadmap, and the only one whose load balancer PQ is frontend-only |
| [oracle-cloud.md](oracle-cloud.md) | Oracle Cloud Infrastructure | The only enterprise key manager with genuine multi-cloud placement |
| [cloudflare.md](cloudflare.md) | Cloudflare | The only source of per-property measurement, and the clearest picture of the origin-side gap |
| [network-appliances.md](network-appliances.md) | Fortinet, Palo Alto, Check Point, Cisco and the rest | The network layer shipped first, because IPsec was the easiest place to add it |
| [certificate-authorities.md](certificate-authorities.md) | Let's Encrypt, DigiCert, Sectigo, GlobalSign, GoDaddy, Network Solutions | No browser-trusted post-quantum certificates exist yet, and Merkle Tree Certificates are the way out |

## The one comparison that matters

| | AWS | Azure | Google Cloud | Oracle | Cloudflare |
|---|---|---|---|---|---|
| Edge, hybrid key agreement | On by default | On by default | On by default | On by default | On by default |
| Load balancer | Opt-in policy | Opt-in / preview | Opt-in SSL policy | Opt-in | Not applicable |
| Managed KMS, post-quantum key types | ML-DSA GA | Tier and region limited; Managed HSM via BYOK only | ML-KEM, ML-DSA, SLH-DSA GA | OCI KMS and OCI Vault | Not applicable |
| Private CA, ML-DSA | GA | GA on Windows Server 2025 | Slated 2027 | Private PKI is yours to run | Building an MTC CA |
| Measurement field | CloudTrail `tlsDetails.keyExchange` | App Gateway and Front Door access logs | Load balancer logs | Load balancer logs | Logpush `ClientTLSKeyExchangeGroup` |
| Published roadmap with dates | Service status table | Quantum Safe Program, 2029 | Roadmap, 2029, by domain | Certification guidance, 2026 | 2029, with an earlier 2027 claim |

The bottom row of the second table is the one to check in your own environment. Every provider has one field that tells you the truth about what you actually negotiated.