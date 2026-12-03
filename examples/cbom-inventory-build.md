# Worked example — building a cryptographic bill of materials

## 1. The starting position

An organisation with around two hundred systems across three clouds and a datacentre, no inventory, and a requirement to produce one. The target is a machine-readable cryptographic bill of materials that CISA's forthcoming minimum elements can be mapped onto.

## 2. The artefact

A cryptographic bill of materials is a machine-readable list of the cryptographic assets in a product or system: the algorithms in use, where they are used, the size of the keys, the certificates, and how confident you are in each entry.

Three formats are in practical use, and they are not interchangeable:

| Format | What it describes | Shape |
|---|---|---|
| **CycloneDX CBOM** | Cryptographic components within a software product | A component list with cryptographic properties attached |
| **SPDX 3.0** | A bill of materials with cryptographic assets as first-class entities | A broader supply-chain format extended for cryptography |
| **A flat inventory table** | What you own, where, and who owns it | A spreadsheet, and the right answer for a first pass |

**Start with the flat table.** Do not adopt a schema before you know what is in it. This example builds the table, then maps it.

## 3. The steps

### Step 1 — Write down the data lifetime first

Before any scanning, write down how long the data in each system must stay confidential. Without this the inventory is a list of algorithms with no priority attached, and a list of algorithms with no priority attached does not get acted on.

| System | Data class | Must stay secret until | Owner |
|---|---|---|---|
| Customer identity store | Personal data, credentials | 2036 | Identity lead |
| Payment authorisation service | Card data | 2036 | Payments lead |
| Analytics warehouse | Aggregated telemetry | 2032 | Data lead |
| Internal wiki | Internal documents | 2030 | Comms lead |

### Step 2 — Find the certificates you already know about

    # from your public certificate transparency logs, or your registrar
    # from the certificate management platform
    certctl list --all --format json > certificates.json

Count them. Most organisations are surprised by this number, and it is usually the cheapest part of the inventory to build because the data already exists.

### Step 3 — Find the TLS endpoints you already know about

    # external, from outside your network
    for host in $(cat hosts.txt); do
      echo "=== $host"
      openssl s_client -connect $host:443 -servername $host </dev/null 2>/dev/null \
        | openssl x509 -noout -text | grep -E 'Signature Algorithm|Public Key Algorithm'
      openssl s_client -connect $host:443 -servername $host </dev/null 2>/dev/null \
        | grep 'Negotiated TLS1.3 group'
    done

This gives you, per host, the signature algorithm, the public key algorithm and the negotiated group. Three facts about each of your public endpoints, in one pass.

> **Note — a scan is not an inventory.** This step sees only what is reachable from where you are standing. It misses cryptography inside application code, inside databases, inside cloud key management services, inside third-party libraries, and inside operational technology firmware. A scan is one input to the inventory. It is not the inventory, and a programme that stops here will produce a document that looks complete and is not.

### Step 4 — Find the cryptography in the code

    # algorithm names and key sizes, in your own repositories
    grep -rniE 'rsa|ecdsa|ecdh|diffie|pkcs1|oaep|x509|pem_|2048|4096|p-256|p-384' src/ \
      | grep -v '_test.go' | head -100

Each hit is a place where the algorithm is fixed at build time. You are not migrating these now; you are counting them, because the count is the argument for agility.

### Step 5 — Find the cryptography in the cloud and the datacentre

    # AWS KMS keys
    aws kms list-keys --region eu-west-1 --output json
    # Azure Key Vault keys
    az keyvault key list --vault-name example-prod --output json
    # Google Cloud KMS keys
    gcloud kms keys list --location=global
    # HSMs and appliances
    # Cisco Secure Firewall, FortiGate, PAN-OS, NetApp, IBM NIM

Record the key management system, the algorithm, the key size, and the key identifier. These are the assets you will be asked about, because they are the ones you cannot rotate quickly.

### Step 6 — Find the cryptography in the dependencies

    # go.mod
    grep -E 'x/crypto|tls|crypto' go.mod
    # package-lock.json
    grep -oE '"[a-z@/-]*(tls|crypto|jose)[a-z@/-]*": *"[^"]*"' package-lock.json | head -40

Libraries are where the least visible cryptography lives, and it is often the oldest. A library pinned to a version that hardcodes RSA-2048 is a migration item you will not find by scanning the network.

### Step 7 — Find the cryptography in the operational estate

Every device whose firmware you cannot rebuild. Ask each supplier in writing: does this device support post-quantum key agreement, and if not, when and for how long is the current configuration supported? The answer goes in the inventory with a date, because a supplier answer without a date is not an answer.

### Step 8 — Assemble the table

| ID | System | Layer | Where | Algorithm | Key size | Data lifetime | Quantum-vulnerable | Owner | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| C-001 | Public web, example.com | Network | CloudFront | RSA-2048 / X25519 | 2048 | 2032 | **Yes** | Web lead | High |
| C-002 | Service mesh, namespace payments | Application | Istio | ECDSA-P-256 | 256 | 2036 | **Yes** | Platform | High |
| C-003 | Identity store, at-rest | Systems | KMS | AES-256-GCM | 256 | 2036 | No | Identity lead | High |
| C-004 | Payment gateway, legacy appliance | Network | Datacentre | RSA-2048 | 2048 | 2036 | **Yes** | Payments lead | Medium |

The last column is the one people leave out and the one that makes the document useful: **confidence**. Where you are guessing, say so, and the guessing is a work item.

### Step 9 — Add the fields the CISA guidance will require

CISA is due to publish the minimum elements for a cryptographic bill of materials around **19 March 2027** under EO 14412 Sec. 5(b)(3). The elements it names will describe what to assess, in hardware and software elements. Two things are worth doing now regardless of what the guidance says exactly:

1. **Record the asset state, not just the algorithm.** An algorithm with a key size and an owner is a record. An algorithm with its state, its location and its data lifetime is a risk assessment.
2. **Make it machine-readable from the start.** A CSV with a fixed column set is enough, and it can be generated into CycloneDX or SPDX later. A hand-maintained document in a word processor cannot.

## 4. The verification

Three numbers, and they are the numbers you will report to the board:

- **Coverage.** Percentage of inventoried systems with a named owner. Target 100% of high impact systems.
- **Quantum-vulnerable exposure.** Percentage of systems whose protection outlives the algorithm. Target: every one of them has a date and a plan.
- **Confidence.** Percentage of entries with confidence High. The gap between High and Medium is your next work queue.

    # count by vulnerability and confidence
    awk -F',' 'NR>1 {print $8, $11}' cbom.csv | sort | uniq -c | sort -rn

## 5. What this does not prove

- **That you have found everything.** Coverage is against what you know about, not against what exists. A high coverage number over an incomplete list is the most dangerous artefact in this whole exercise.
- **That the algorithm list is the risk.** The risk is the combination of algorithm, data lifetime and key state.

## 6. What breaks, and how to undo it

Nothing breaks. This document is read-only and regenerable. The thing that breaks is the programme if the inventory is not maintained, and the fix is a monthly job rather than a project — put the generation in your pipeline and fail the build when the table has drifted more than a month from the estate.
