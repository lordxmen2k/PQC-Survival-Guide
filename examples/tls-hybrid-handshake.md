# Worked example — the TLS 1.3 hybrid handshake

## 1. The starting position

A web server on Linux, OpenSSL 3.5, and a client that supports the hybrid group. We are going to watch one handshake happen and account for every byte.

## 2. The artefact

    openssl s_client -groups X25519MLKEM768 -connect example.test:443 -msg -tls1_3

The `-msg` flag shows the raw handshake messages. This is the closest you can get to looking at the bytes.

## 3. The steps

### Step 1 — Watch the ClientHello

The ClientHello carries the list of groups the client offers and, for each, a key share. With a hybrid group enabled the client sends **two** key shares in the same flight: the ordinary X25519 share and the ML-KEM-768 public key.

Look for the key share section and count the entries. You will see the X25519 share of 32 bytes and the ML-KEM-768 public key of 1,184 bytes.

### Step 2 — Watch the ServerHello

The server replies with its own key share and the ML-KEM ciphertext: **1,088 bytes**.

### Step 3 — Account for the difference

| | Classical | Hybrid |
|---|---|---|
| ClientHello key share | 32 bytes | 32 + 1,184 = 1,216 bytes |
| ServerHello key share | 32 bytes | 32 + 1,088 = 1,120 bytes |
| Extra bytes on the wire | — | about 2.3 KB |

That is the entire cost of post-quantum key agreement in the handshake. DigiCert's assessment is that it has minimal impact on handshake latency, and the measured figure from Chrome's own deployment is a **4% increase in TLS handshake latency**.

### Step 4 — Confirm both halves were used

    openssl s_client -groups X25519MLKEM768 -connect example.test:443 -tlsextdebug

The ServerHello in the trace shows the negotiated group and the key exchange length. A hybrid negotiation shows a key exchange length larger than the classical one — around 1,200 bytes rather than 32 — which is the visible proof that both secrets contributed to the session key.

### Step 5 — Compare with the classical negotiation

    openssl s_client -groups X25519 -connect example.test:443 -msg -tlsextdebug

Now the key exchange length is 32 bytes. The difference between the two traces is the whole story: the classical case derives the session key from one secret, the hybrid case from two.

## 4. The verification

    Negotiated TLS1.3 group: X25519MLKEM768

A negotiated group of X25519 means you asked for hybrid and did not get it. The usual causes are a server whose TLS library is older than OpenSSL 3.5, or an explicit group list on the server that omits the hybrid group.

## 5. What this does not prove

- **That your traffic is protected.** It proves the key agreement is post-quantum. Your certificate may still be RSA or ECDSA, and an attacker who breaks the signature algorithm can impersonate the server even with a perfect key exchange. See `certificate-chain-root-first-migration.md`.
- **That the data at rest is protected.** Nothing here touches your database.
- **That the connection is confidential from a future quantum computer.** It is, against a quantum adversary who records the traffic today. It is not, against one who breaks your certificate later.

## 6. What breaks, and how to undo it

If the handshake fails after you set the group, the client and the server do not share a group. The fix is to append the classical group to the list: `X25519MLKEM768:X25519`. To undo the change entirely, remove the `ssl_ecdh_curve` line and reload.
