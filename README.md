# FiberPay

**Instant, near-zero-fee checkout on the Fiber Network.**

FiberPay is a merchant payment product built on [Fiber Network](https://www.fiber.world), the payment-channel network for CKB. A merchant creates a payment link in one click; the customer pays a real Fiber invoice; the merchant dashboard settles the moment the payment is delivered on-chain.

- **Live demo:** https://quotes-christmas-copyright-hurricane.trycloudflare.com
- **Network:** Nervos CKB testnet (Fiber v0.10.1)
- **Track:** Show Me the Use Case — Fiber Network Product Hackathon

---

## 1. The problem

Accepting crypto payments is still painful for small merchants:

- Card processors charge 2.9% + $0.30 and hold funds for days.
- On-chain payments are slow and fees spike exactly when demand is high.
- Existing crypto checkouts ask the customer to install a wallet, pick a chain, and copy a long address. Most buyers drop off.

For merchants in emerging markets, cross-border fees and settlement delays are worse. A coffee shop in Indonesia paying a supplier in Singapore can lose 5–8% and wait three days.

## 2. The product

FiberPay is a hosted checkout with three screens:

1. **Merchant dashboard** (`/`) — create a payment for an amount and a description; see recent payments and their live status.
2. **Checkout** (`/pay/:id`) — the customer sees the amount, the description and a real Fiber invoice. They can copy the invoice into any Fiber wallet, or use the demo wallet button on testnet.
3. **Receipt** — when the Fiber payment is delivered, the checkout flips to “Payment received” with the payment hash. No polling by the customer, no confirmation email.

Every invoice is a genuine Fiber invoice issued by our node. Every payment is a genuine HTLC routed over a Fiber channel. The dashboard does not simulate anything: it reads `get_invoice` from the node.

## 3. Why Fiber

- **Instant finality:** the demo settles in ~1–3 seconds, versus minutes for on-chain CKB.
- **Near-zero fee:** the Fiber payment in our demo costs a fraction of a cent; card rails cost 2.9%.
- **Any asset:** Fiber supports CKB and RGB++ assets, so the same checkout can later accept stablecoins.
- **No custody of customer funds during the payment:** the customer's wallet signs the invoice; FiberPay only receives.
- **Merchant-friendly:** the merchant runs one node and gets a webhook-ready API.

## 4. Target audience

- **Primary:** small online merchants and creators selling digital goods (API credits, subscriptions, files, community access) who already hold crypto or serve crypto-native buyers.
- **Secondary:** marketplaces and game economies that need metered, pay-as-you-go billing with tiny tickets.
- **Beachhead:** Indonesian and Southeast Asian crypto merchants, where cross-border settlement is expensive and Fiber's low fees matter most.

## 5. Market research & PMF

- Crypto payment volume keeps growing, but checkout conversion is the bottleneck: wallet setup and chain selection are the top drop-off reasons.
- Merchants want one integration, not five chains. Fiber's channel model gives them one rail with instant settlement.
- Our wedge is *digital goods and metered access*: small tickets where card minimums ($0.30) make the unit economics impossible. Fiber's sub-cent fees make $0.10 payments viable.
- Early signal plan: onboarding 10 merchants from CKB/Nervos communities, measuring invoice → paid conversion, and comparing it with their current processor.

## 6. User acquisition

- Launch in the Nervos/CKB Telegram and Discord communities.
- Partner with Fiber wallets (JoyID, UTXO Global) as a “Pay with Fiber” button.
- Offer a free hosted checkout for the first 50 merchants.
- Content: “accept CKB payments in 5 minutes” tutorials for Indonesian and English audiences.

## 7. Architecture

```
Customer wallet ── Fiber invoice ──►  FiberPay node A (merchant)
                                      │  channel (400 CKB inbound)
                                      │
Demo wallet node B ── send_payment ──►┘

FastAPI (127.0.0.1:8900) ── JSON-RPC ──► fnn A (127.0.0.1:8227)
        │                                   fnn B (127.0.0.1:8237)
        └── SQLite invoice store ── Cloudflare Tunnel ── public URL
```

- Two Fiber nodes run on CKB testnet. Node A is the merchant (receiver); node B is a demo customer wallet.
- A public channel `0x94d1179b…` gives the merchant 400 CKB of inbound liquidity.
- The backend issues invoices with `new_invoice`, polls `get_invoice` for settlement, and stores state in SQLite.
- The customer-facing page never touches private keys.

## 8. Technical breakdown (Fiber usage)

| Step | Fiber RPC | Purpose |
|---|---|---|
| Create payment | `new_invoice` | Issue a real Fiber invoice (amount, currency `Fibt`, description, expiry) |
| Pay | `send_payment` | Customer wallet pays the invoice over the channel |
| Settle | `get_invoice` | Merchant sees status `Paid` when the HTLC is settled |
| Liquidity | `open_channel` / `list_channels` | Merchant keeps inbound capacity to receive |
| Ops | `node_info`, `list_peers` | Health and connectivity |

The invoice is a standard Fiber invoice string (`fibt…`), so any Fiber wallet can pay it, not just our demo wallet.

## 9. Roadmap

- **Now:** hosted checkout, invoice lifecycle, receipt, demo wallet.
- **Next:** webhooks + API keys, QR codes, multi-asset invoices (RGB++/stablecoins), refunds.
- **Later:** non-custodial merchant onboarding (bring your own node), subscription/metered billing, POS mode.

## 10. Go-to-market

1. Free hosted tier for early merchants.
2. Wallet partnerships for a “Pay with Fiber” button.
3. Paid tier: 0.5% per transaction or $9/month, undercutting card processors.
4. Expand from digital goods to cross-border supplier payments.

## 11. Team

- Alfonova — full-stack and infrastructure (Fiber node, payments, frontend).

## 12. AI tooling allowance

Used for coding assistance, video narration and documentation drafting. Estimated claim: $20.

---

## Run it locally

```bash
cd fiberpay
uvicorn app:app --host 127.0.0.1 --port 8900
```

Environment: `FNN_A`, `FNN_B`, `CURRENCY`, `BASE_URL`, `FIBERPAY_DB`.

The node data directories and wallet keys are not part of this repository.
