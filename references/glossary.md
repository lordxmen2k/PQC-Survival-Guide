# Glossary

Every term the book uses, in plain words. If a term is not here, it does not belong in the book.

## The cryptography

**Post-quantum cryptography (PQC)** — Encryption and signing designed to survive a future quantum computer. *Quantum-resistant* and *quantum-safe* mean the same thing but are marketing words rather than standards.

**Quantum-resistant / quantum-safe** — The same claim as post-quantum, in words that are not a standard. Do not use them where a standard is meant.

**Cryptographically relevant quantum computer (CRQC)** — A quantum computer large enough to break today's encryption.

**Harvest now, decrypt later** — Attackers record encrypted data now and decrypt it years later, when the capability exists. This is the reason the transition is urgent now rather than later.

**Shor's algorithm** — The quantum method that breaks RSA and elliptic-curve mathematics.

**Grover's algorithm** — The quantum method that weakens symmetric search. It does not break AES-256; it reduces its effective strength to 128 bits, which is why the symmetric standards survive unchanged.

**Symmetric encryption** — One shared key both locks and unlocks. Examples: AES, ChaCha20.

**Asymmetric encryption / public-key cryptography** — A public key locks, a matching private key unlocks. Examples: RSA, ECDSA, ML-KEM, ML-DSA.

**Key encapsulation mechanism (KEM)** — The modern way two computers agree a shared secret, without exchanging a key. NIST's is ML-KEM.

**Digital signature** — A mathematical proof, made with a private key, that a message came from the holder of a particular public key and has not been altered.

**ML-KEM** — The NIST standard for key agreement, FIPS 203, formerly CRYSTALS-Kyber.

**ML-DSA** — The NIST standard for signatures, FIPS 204, formerly CRYSTALS-Dilithium.

**SLH-DSA** — The NIST standard for signatures based purely on hashing, FIPS 205, formerly SPHINCS+. Slow, large signatures, small keys; used where the key has to be tiny, such as firmware.

**LMS and XMSS** — Older hash-based signature schemes with state. In the CNSA 2.0 suite for firmware signing.

**HQC** — The backup key-agreement algorithm NIST is still standardising.

**Lattice** — A grid of numbers. The hard mathematics underneath the new standards.

**Module-LWE** — The specific hard problem that ML-KEM and ML-DSA are built on. It is the subject of Anthropic's November 2026 papers.

**Key establishment** — Agreeing a shared secret. The handshake part of TLS.

**Hybrid cryptography** — Running an old algorithm and a new one together, so the connection survives if either one does.

**Key agility** — Being able to change algorithms without rebuilding the system.

**Algorithm agility** — The same idea, applied to the algorithm choice specifically.

**Cryptographic inventory** — A live record of every algorithm, key and certificate you use, and where each one lives.

**CBOM** — A Cryptographic Bill of Materials. The software-bill-of-materials idea, applied to cryptography.

**SBOM** — A Software Bill of Materials. A list of what software is inside a product.

**112-bit security strength** — The NIST yardstick for how hard a key is to break.

**Quantum key distribution** — Sharing keys using quantum physics. A different technology with a different cost and a different trust model. Not a substitute for PQC.

## The protocols and plumbing

**TLS** — The protocol that secures web traffic. Version 1.3 is current.

**TLS handshake** — The opening conversation where a browser and a server agree how to talk.

**Key exchange group / named group** — The agreed set of algorithms for that opening conversation.

**X25519** — The ordinary fast curve currently used for key agreement.

**X25519MLKEM768** — The hybrid group: X25519 together with ML-KEM-768.

**Cipher suite** — The agreed set of algorithms for encrypting the data itself.

**Certificate** — A signed statement binding an identity to a public key.

**Public key infrastructure (PKI)** — The whole system of authorities, certificates and revocation.

**Certificate authority (CA)** — The organisation that signs certificates.

**Root certificate** — The top of a certificate chain. Every other certificate points up to it.

**Intermediate CA** — A CA signed by a higher CA, used to issue end certificates.

**Root-first migration** — Replacing the top of the chain before the leaves. The opposite of normal leaf-first rotation, and required for post-quantum authentication to mean anything.

**Merkle Tree Certificate (MTC)** — A way to sign a batch of certificates once, so each certificate stays small.

**Certificate Transparency (CT)** — The public log of issued certificates, so mis-issuance is detectable.

**ACME** — The automated protocol that issues and renews certificates without human involvement.

**TLS termination** — The point where a load balancer or CDN ends the encrypted connection.

**Origin server** — The real web server behind a CDN or load balancer.

**Pass-through** — Letting encrypted traffic continue to the origin rather than ending it.

**IPsec / IKEv2** — The VPN standards; IKEv2 is the key-negotiation part.

**BGP** — The protocol that moves routing information between internet providers.

**RPKI** — The system that cryptographically proves who may announce which addresses.

**DNSSEC** — Cryptographic signing of DNS records.

**S/MIME, DKIM** — The two ways email proves who sent a message.

**HSM** — Hardware Security Module. A tamper-resistant box that holds private keys.

**KMS** — Key Management Service. A cloud service that holds keys for you.

**BYOK** — Bring Your Own Key. You keep the key; the cloud uses it.

**Crypto-agile orchestration** — A control plane that lets you change algorithms centrally.

**mTLS** — Mutual TLS. Both sides of a connection prove who they are.

**Service mesh** — The layer that encrypts every service-to-service call in a cluster.

**Sidecar proxy** — The small proxy beside each service that does the encrypting.

**etcd** — The Kubernetes store of cluster state and secrets.

**cert-manager** — The Kubernetes tool that issues and renews certificates automatically.

**Ingress controller** — The component that turns outside traffic into calls to your services.

**Envoy Gateway** — The ingress controller Kubernetes projects now recommend, replacing the retired ingress-nginx.

**Share ordering** — Which key share is sent first. Sending the classical one first costs a retry.

**Initial congestion window** — How much data a connection may send before waiting for a reply. 14.5 KB in practice.

**TCP flight limit** — The size of one burst of data on the wire.

## The government and commercial vocabulary

**FIPS** — The US publication series for cryptographic standards. FIPS 203, 204 and 205 are the three post-quantum standards.

**NIST IR** — A NIST Internal Report. Guidance rather than a standard. IR 8547 is the transition roadmap.

**CNSA 2.0** — The NSA's required algorithm set for US national security systems.

**NSS** — National Security Systems, the formally designated US systems the NSA protects.

**EO** — Executive Order. A US presidential instruction binding federal agencies.

**OMB** — The US Office of Management and Budget.

**ONCD** — The White House Office of the National Cyber Director.

**CISA** — The US Cybersecurity and Infrastructure Security Agency.

**ACSC** — The Australian Cyber Security Centre.

**CSA** — Singapore's Cyber Security Agency.

**KISA** — Korea's Information Security Agency.

**FIPS 199** — The document that assigns confidentiality, integrity and availability impact levels.

**HVA** — High value asset. A federal asset on the protected list, per OMB M-19-03.

**NIS2** — The EU cybersecurity directive.

**DORA** — The EU regulation for financial entities' operational and ICT resilience.

**PCI DSS** — The payment-card industry's security standard, enforced contractually.

**CA/Browser Forum** — The body that sets web certificate rules and lifetimes.

**CBOM minimum elements** — The list CISA is due to publish of what a cryptographic bill of materials must contain, around 19 March 2027.

**No-regret move** — A step worth doing whether or not quantum arrives.

**Managed crypto-agility service** — Someone else runs the agility control plane for you.

**PQ gateway** — A box that adds new cryptography in front of an old system you cannot change.

**Compensating control** — A different measure used when the preferred one is not possible.
