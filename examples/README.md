# Worked examples

An example is not an illustration. It is the whole method, applied to one artefact, with every intermediate value shown, so that a reader can reproduce it and a reader who is sceptical can check it.

| Example | What it takes | What it proves |
|---|---|---|
| [The nginx migration, end to end](nginx-single-host-migration.md) | One Linux VM, nginx, OpenSSL 3.5 | How hybrid key agreement is turned on and verified, and how the two failure modes behave |
| [The TLS 1.3 hybrid handshake](tls-hybrid-handshake.md) | One connection | What actually changes on the wire, byte for byte, and what it costs |
| [Root-first certificate migration](certificate-chain-root-first-migration.md) | A private PKI | Why the order of migration is the opposite of what people expect |
| [Building a cryptographic bill of materials](cbom-inventory-build.md) | A spreadsheet and a scanner | What an inventory must contain to be worth anything |

## The shape of every example

1. **The starting position**, stated precisely enough that someone else could verify it.
2. **The artefact**, shown in full rather than described.
3. **Each step**, with the command, the output, and what the output means.
4. **The verification**, which proves the step worked.
5. **What it does not prove**, which is where most examples are dishonest.
6. **What breaks**, and how to undo it.
