# Google Cloud

## 1. What is already on by default

- **google.com and *.googleapis.com** implement NIST-standardised ML-KEM in hybrid mode.
- **Cloud KMS is generally available for ML-KEM, ML-DSA and SLH-DSA.** Google Cloud KMS documents ML-KEM-768 directly — the only one of the three major providers documented to expose a KEM operation natively in its managed key service.
- **ALTS**, Google's internal application-layer transport, became quantum-confidential in 2025.

## 2. What is opt-in

- **Application and proxy load balancers** support X25519MLKEM768 for TLS 1.3, **opt-in**: enabled only when an SSL policy sets it explicitly. Google's documentation gives a three-stage rollout — disabled by default now, then enabled, then default.
- **Load balancer PQ key exchange is enabled by default for client-to-load-balancer connections.** Google Cloud Load Balancing documentation states that post-quantum key exchange is supported **only for frontend TLS connections**.

## 3. What is still classical

- **Backend traffic.** The load balancer terminates the frontend connection and speaks classically to the backend unless you configure otherwise.
- **Private CA post-quantum support** — slated for 2027.
- **Cloud IAM** — slated for 2028.
- **Certificate signatures across products** — the broad rollout is 2027.

## 4. The published roadmap

Google is the only major provider with a dated, domain-structured roadmap. First announced 25 March 2026; the dated version published 11 August 2026. **Full post-quantum readiness across Google Cloud by 2029**, with work continuing into the 2030s to track CNSA 2.0 and NIST IR 8547.

| Domain | Target |
|---|---|
| 1. Confidentiality and store-now-decrypt-later protection | **end of 2027** |
| 2. Integrity and non-repudiation — signatures, certificates, identity | **end of 2028** |
| 3. Cryptographic foundations — key management, hardware, agility | **end of 2028** |

## 5. How you measure it

Load balancer logs carry the negotiated key exchange group. Because the frontend default is on and the backend is not, the same project will show two very different numbers on two sides of the load balancer, and the difference is the work.

## 6. The trap

**Frontend only.** This is the single most important sentence in Google's documentation for a migration planner: post-quantum key exchange is supported for frontend TLS connections only. A team that enables it on the load balancer, measures the client-side percentage, and reports a number can report 100% while every backend connection remains classical.

Second trap: the three-stage rollout. If you set the group on a small subset of load balancers and measure across the fleet, the number looks like partial adoption rather than partial configuration.

## 7. Where to look next

- cloud.google.com/blog/products/identity-security/pqc-in-plaintext — the roadmap itself.
- docs.cloud.google.com/load-balancing/docs/post-quantum-tls — the frontend-only statement and the SSL policy settings.
- docs.cloud.google.com/docs/security/encryption-in-transit — the GFE architecture.
