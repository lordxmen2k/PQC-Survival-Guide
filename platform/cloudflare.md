# Cloudflare

## 1. What is already on by default

- **Hybrid post-quantum key agreement is enabled on all domains served through Cloudflare's network.** No configuration, no option, no extra cost.
- **Cloudflare Tunnel** has supported post-quantum encryption for several years, and it has been available to all customers free since 2023.

## 2. What is opt-in

- Almost nothing at the edge. **Cloudflare is the one provider where the edge work is already done.**

## 3. What is still classical

- **The origin.** This is the number that matters: about **12.8% to 15%** of the origin servers Cloudflare connects to support post-quantum key exchange. The share grew from **0.5% to 12.8%** over the period Cloudflare has been tracking it.

## 4. How you measure it

Per zone, per property, from the Logpush dataset:

    # the ClientTLSKeyExchangeGroup field of the http_requests dataset
    # is queryable in Log Explorer

The field records the negotiated key agreement group per request, which means you can answer the question that matters — what fraction of traffic to *this zone* is actually hybrid — and you can answer it weekly.

Cloudflare also publishes two global figures on Radar: the share of HTTPS request traffic using post-quantum key exchange, and the share of scanned origin servers supporting it. The first is about **70% of browser-generated traffic**; the second is the 12.8% figure.

> **Note — the two numbers answer different questions, and the gap between them is the whole remaining workload.** About 70% of browser traffic reaching Cloudflare is post-quantum. About 13% of origins are. The edge protects the first hop. The origin, where the data actually lives, is overwhelmingly still classical.

## 5. The trap

**The latency cost of a retry-based upgrade.** Cloudflare has documented that defaulting post-quantum only through a retry "added unnecessary latency," because modern OpenSSL, BoringSSL and rustls support X25519MLKEM768 but send the ordinary X25519 key share first, and the server has to reject it to retry into the hybrid group. Every retry is a round trip. Configure the hybrid group first; do not let the upgrade happen by retry.

## 6. The target date, and a conflict

Cloudflare **targets 2029** to be fully post-quantum secure across its entire product suite. An earlier Cloudflare post, *Project Quantum Leap*, announced the goal of being fully post-quantum **in 2027**. The two are not reconciled in the public record, and the Quantum Leap post predates the December 2026 events. The book should say both, dated, and note which is later.

## 7. The post-quantum CA

Cloudflare is building a certificate authority that issues **both conventional certificates and Merkle Tree Certificates**, using **ACME and a fork of Boulder** for validation and issuance, plus **Azul** and the **C2SP `tlog-mirror` protocol** for log mirroring. It combines an established root, an ACME-first approach and MTCs.

## 8. Where to look next

- developers.cloudflare.com/ssl/post-quantum-cryptography — PQC in Cloudflare products.
- radar.cloudflare.com/post-quantum — origin-server readiness and the global figures.
- blog.cloudflare.com — the Project Quantum Leap post, the post-quantum visibility post, and the Zero Trust post.
