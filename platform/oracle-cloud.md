# Oracle Cloud Infrastructure

## 1. What is already on by default

- **OCI Key Management Service** and **OCI Vault** provide customer-managed encryption. OCI Vault stores keys in a **FIPS 140-2 Level 3-certified HSM**.
- Oracle's own certification guidance, published 18 June 2026, states plainly: **Post-quantum cryptography preparation window is now.**

## 2. What is opt-in

- **Load balancers** use the same shape as the other clouds: a TLS policy naming the hybrid group.
- **Oracle Key Vault** gives the enterprise key estate one control plane across OCI, Azure, AWS, Google Cloud, or on-premises hardware or virtual machines, speaking **OASIS KMIP**.

## 3. What is still classical

- Oracle Database endpoints, unless the database is reached through a load balancer or gateway you control.
- Certificate signatures, for public web properties.

## 4. The thing that is different about Oracle

**Oracle Key Vault is the only enterprise key-management product in the survey with genuine multi-cloud placement.** For an estate that spans Oracle and another cloud, or that spans cloud and on-premises, this is a different architectural choice from the others, and it is worth evaluating on its merits rather than assuming the hyperscaler native key service is the answer.

**The external-vault capability** is the second distinctive feature. OCI KMS can forward cryptographic operations to **Thales CipherTrust Manager**, which exposes a network endpoint, while the enterprise retains control of the key. The documented integration is Thales CipherTrust Manager v2.20, last updated 23 November 2026.

Oracle Database@Azure and Autonomous Container Database support **cross-tenancy OCI Vault and Master Encryption Key**. Autonomous Database on Exadata added customer-managed SSL certificate rotation with buffer time in the 15 September 2026 release notes.

## 5. How you measure it

Load balancer logs, for the frontend. For the key estate, the inventory itself is the measurement: which keys, which algorithm, which key store.

## 6. The trap

**Confusing public and private certificate governance.** Oracle's guidance draws the distinction explicitly and it is the distinction that trips people up. Public certificates are constrained by the CA/Browser Forum — chain length limits, and lifetimes falling to 200 days from 15 March 2026, 100 days from 15 March 2027 and 47 days from 15 March 2029. Private certificates are governed by your own hierarchy: your own extended key usages, your own validity periods, your own roots. A bank reading the public rules and applying them internally will build a private PKI it does not need.

## 7. Where to look next

- oracle.com/security/cloud-security/key-management — OCI KMS and OCI Vault.
- oracle.com/security/database-security/key-vault — Oracle Key Vault and its multi-cloud deployment options.
- blogs.oracle.com/cloud-infrastructure — Certificate Best Practices for 2026 and Beyond.
- Thales documentation, CipherTrust Manager v2.20 — the OCI external resources page.
