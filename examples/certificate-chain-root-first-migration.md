# Worked example — root-first certificate migration

## 1. The starting position

An organisation with a private PKI: one root, two intermediates, and several hundred certificates issued from them, used for service-to-service mutual TLS and for internal workload identity. The certificates are RSA-2048 and ECDSA-P-256. The plan is to move to ML-DSA.

## 2. The artefact — the chain as it is today

    $ openssl verify -show_chain -CAfile root.pem leaf.pem
    leaf.pem: OK
    Chain:
    depth=0: leaf.pem (untrusted)
    depth=1: intermediate-1.pem (untrusted)
    depth=2: root.pem (untrusted)

Every link in that chain is signed with a classical algorithm. The chain as a whole provides classical authentication, whatever you do to the leaf.

## 3. The steps

### Step 1 — Establish the target parameter set

CNSA 2.0 requires **ML-DSA-87** for all classification levels, and ML-DSA is FIPS 204. For a private PKI that is not under CNSA 2.0, **ML-DSA-65** is the sensible default: it is the middle parameter set, it is what DigiCert Private CA recommends for most use cases, and it is a reasonable balance of key size against the handshake overhead documented below.

Default: **ML-DSA-65**. Move to 87 only if a contract or a regulator requires it.

### Step 2 — Measure the size before you commit

    $ openssl genpkey -algorithm ML-DSA-65 -out test-root.key
    $ openssl req -new -x509 -key test-root.key -out test-root.pem -subj '/CN=Example Root' -days 365
    $ ls -l test-root.pem test-root.key
    -rw-r--r-- 1 root root  1087 test-root.pem
    -rw------- 1 root root  1984 test-root.key

An ML-DSA-65 root certificate is around **1,952 bytes** of public key plus the signature. Now check what a chain of these does to a handshake:

    $ openssl s_client -connect example.test:443 -CAfile root.pem </dev/null 2>&1 \
        | grep -E 'Certificate chain|depth='
    depth=0: leaf (untrusted)
    depth=1: intermediate (untrusted)
    depth=2: root (untrusted)

Three ML-DSA-65 certificates in a chain put roughly **15 KB** of signature into the handshake, before the ServerHello. That is at the edge of the 14.5 KB TCP initial congestion window, and exceeding it causes the discrete extra round trips that arXiv:2604.24869 measures as jumps in time to first byte.

> **Note — this is the step where most projects discover they have a problem.** The chain is three deep and every link is now a large signature. Two mitigations exist and you should pick one deliberately: **shorten the chain to two certificates** (root plus leaf, dropping the intermediate), which removes roughly a third of the signature bytes; or **keep the root classical and the issuing chain post-quantum**, which gets you a hybrid chain — see Step 5.

### Step 3 — Create the post-quantum root

Do not overwrite the existing root. Create a second root alongside it, and let both live during the transition.

    $ openssl genpkey -algorithm ML-DSA-65 -out pq-root.key
    $ openssl req -new -x509 -key pq-root.key -out pq-root.pem \
        -subj '/CN=Example PQ Root' -days 7300

**Root-first means the new root exists and is trusted before anything is issued from it.** The order is:

1. Create the post-quantum root.
2. Distribute the new root certificate to every relying party. In a container estate that means putting it in the trust bundle of every image and every node.
3. Only then issue post-quantum intermediates from the new root.
4. Only then issue post-quantum leaves from the new intermediate.

Skip step 3 and you have a chain whose root is classical, which provides no post-quantum authentication at all.

### Step 4 — Issue the post-quantum intermediate

    $ openssl genpkey -algorithm ML-DSA-65 -out pq-intermediate.key
    $ openssl req -new -key pq-intermediate.key -out pq-intermediate.csr \
        -subj '/CN=Example PQ Issuing CA'
    $ openssl x509 -req -in pq-intermediate.csr -CA pq-root.pem \
        -CAkey pq-root.key -set_serial 0x1000 -days 3650 \
        -extfile <(printf 'basicConstraints=critical,CA:TRUE\nkeyUsage=critical,keyCertSign,cRLSign') \
        -out pq-intermediate.pem

### Step 5 — Choose the chain shape deliberately

You have three options, and the choice changes what you are actually buying.

| Chain | Root | Intermediate | Leaf | Post-quantum authentication? | Chain size |
|---|---|---|---|---|---|
| A | classical | classical | classical | No | small |
| B | classical | ML-DSA | ML-DSA | Partially — the leaf is post-quantum, the anchor is not | medium |
| C | ML-DSA | ML-DSA | ML-DSA | Yes | large, and may exceed the congestion window |

**Default: Option B**, with a shortened two-certificate chain. It gives you post-quantum authentication on every leaf certificate you issue, avoids the size problem, and does not require every relying party to trust a brand-new root on day one. Move to Option C when the handshake measurements on your real path show it fits, and when the trust distribution is ready.

### Step 6 — Issue a leaf from the new intermediate

    $ openssl genpkey -algorithm ML-DSA-65 -out service.key
    $ openssl req -new -key service.key -out service.csr -subj '/CN=service.internal'
    $ openssl x509 -req -in service.csr -CA pq-intermediate.pem \
        -CAkey pq-intermediate.key -set_serial 0x2001 -days 397 \
        -extfile <(printf 'keyUsage=critical,digitalSignature\nextendedKeyUsage=serverAuth,clientAuth') \
        -out service.pem

Note the **397-day** lifetime. Publicly trusted certificates are moving to 200 days on 15 March 2026, 100 days on 15 March 2027 and 47 days on 15 March 2029. Build your renewal pipeline now, because you will need it within two quarters and it is the natural vehicle for post-quantum issuance.

### Step 7 — Point the relying parties at the new chain

In a container estate, the trust bundle is part of the image. That makes this a build-pipeline change, not a certificate change:

    $ openssl verify -CAfile pq-root.pem -untrusted pq-intermediate.pem service.pem
    service.pem: OK

Distribute `pq-root.pem` into the trust store of every image and every node that validates service certificates. In Kubernetes that is a ConfigMap mounted into the pods, or the `cert-manager` trust bundle, and it must land in the same release as the first certificate that depends on it.

### Step 8 — Issue the new certificates before you retire the old ones

Both chains must validate simultaneously during the cutover, because you will not replace every leaf at once and you cannot take an outage to do it.

    $ openssl verify -CAfile root.pem -untrusted intermediate-1.pem leaf.pem && echo 'old chain still valid'
    $ openssl verify -CAfile pq-root.pem -untrusted pq-intermediate.pem service.pem && echo 'new chain valid'

Then retire the old chain only when the last old certificate has expired.

## 4. The verification

Three checks, all of which must pass before you close the change:

1. **Chain validity**, from a relying party, using only the new trust bundle: `openssl verify` as above.
2. **Negotiated group**, against the live service: `openssl s_client -groups X25519MLKEM768 -connect service.internal:443`. The key agreement is independent of the certificate and should already be hybrid from the edge work.
3. **Signature algorithm**, from the served certificate: `openssl s_client ... | openssl x509 -noout -text | grep 'Signature Algorithm'`, which should now report ML-DSA-65.

## 5. What this does not prove

- **That the chain is trusted by the other side.** A PKI migration is a trust-distribution exercise. The certificates are correct and the roots are not deployed.
- **That public web certificates are post-quantum.** They cannot be, yet.
- **That mutual TLS works between two services you have not both migrated.** Until every peer trusts the new root, one side will reject the other.

## 6. What breaks, and how to undo it

| Symptom | Cause | Fix |
|---|---|---|
| Handshake fails with an unknown CA error | The new root is not in the relying party trust store | Deploy the root before issuing any certificate from it |
| Handshake times out after the change | The new intermediate is not sent in the chain | Configure the server to present the full chain |
| Clients work, monitoring does not | The probe uses the old root | Update the probe trust store at the same time |
| Slower handshakes than expected | ML-DSA chain size against the congestion window | Shorten the chain to two certificates — see Step 2 |

To undo: point the service back at the old intermediate, and let the old certificates expire. Nothing is destroyed, which is why the new root is created alongside the old one rather than replacing it.
