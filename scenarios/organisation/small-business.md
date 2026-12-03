# Scenario — Small business

**Profile.** Fewer than fifty staff. No security team. Outsourced IT. One or two public websites, maybe a SaaS product, possibly an e-commerce site. Somebody in the office is the IT department.


## 1. What this is, in ordinary words

Your website and your customer records are protected by encryption that was designed to be unbreakable by the computers of the 1980s. It still is, by those computers. The point of a post-quantum change is to use encryption that would also survive a computer built for the 2040s, before one exists.

## 2. Why it matters to you

Two reasons, and only one of them is about computers.

- **The law and your contracts.** If you take card payments, the card scheme already requires a cryptographic inventory and a viability monitoring plan. See Step 1.
- **Your customers data.** If you hold customer personal data and it must stay confidential for a decade, you are exposed on exactly the same timeline as a bank, whether or not you think of yourself as one.
## The honest scoping

You are not running a post-quantum migration programme. You are running three tasks, and the only one that is genuinely yours is the first.

1. **Find out whether you hold anything that has to stay secret for a decade.** For most small businesses the answer is no, or nearly no. Payment card data is the exception, and the card scheme already requires the inventory — see PCI DSS below.
2. **Make sure the thing you do control is protected.** For most small businesses that is one domain name and one web server.
3. **Ask your suppliers what they are doing.** Your host, your payment processor, your SaaS provider, your accountant software. Most of your cryptography is theirs, and several of them have already moved.

> **Note — you are probably already more protected than you think.** The large platforms turned on hybrid post-quantum key agreement by default across 2025 and 2026, and most small businesses run on those platforms. If your website is behind Cloudflare, CloudFront, Azure Front Door or Google Cloud load balancing, your browser-to-edge traffic is already post-quantum. The thing you still own — the web server behind it — is where to start.

## 4. The steps

### Step 1 — Settle the payment card obligation

If you take card payments, PCI DSS v4.0.1 requirements 12.3.3 and 4.2.1.1 have applied since 31 March 2025. Produce the four things they ask for: the cipher suite and protocol inventory, the viability monitoring, the response plan, and the trusted key and certificate inventory. Your acquirer will ask. This is the one piece of the work that is compulsory today.

### Step 2 — Protect the one server you own

Follow `scenarios/deployment/single-host-web.md` exactly. It is one hour of work in the common case and it needs no budget.

### Step 3 — Ask your suppliers, in writing, and keep the answers

Send each of them the same three questions: which of your connections to us use post-quantum key agreement, when will the rest, and how long will you support the current configuration. Your host, your payment processor, your accountant software, your mail provider, your file sharing.

### Step 4 — Write down the data lifetime answer

Ask the business owner one question — how long must customer personal data stay confidential? — and write the answer down. Under five years, the exposure is small. Over ten, you have the same problem as a bank and you should read `scenarios/organisation/regulated-financial-institution.md`.

### Step 5 — Check the renewal calendar

Publicly trusted certificates are reissued twice a year from 15 March 2026 and five times a year from 15 March 2027. If you renew manually, automate it now. If you automate it, you have a vehicle for post-quantum certificates when they arrive.

## 5. What this does not cover

- **A cryptographic bill of materials.** Not proportionate at this size. A spreadsheet of your domains, your servers and your suppliers is enough.
- **A PQ gateway.** You will not have a legacy system that cannot be replaced.
- **Hybrid certificates.** Nothing in your estate justifies it, and you cannot get browser-trusted ones yet anyway.
- **A budget.** There is no budget line for this, and there should not be.

## 6. The trap and what to watch

- Your acquirer or payment processor own migration. They will change their API contract and tell you.
- The domain and hosting renewal. Each renewal is a chance to move to a host that has already turned on hybrid at the edge.
- Your next software purchase. Ask whether it supports TLS 1.3 and post-quantum key agreement.

## 7. The measurement

You can measure all of this yourself, without a platform tool: from any machine outside your network, `openssl s_client -connect yourdomain:443` and read the negotiated group. Run it weekly from a scheduled job and you have a number that tells you whether the configuration survived a restart or a redeploy.
