# FiberPay — Hackathon Submission

**Track:** Show Me the Use Case — Fiber Network Product Hackathon
**Project:** FiberPay
**One-liner:** Instant, near-zero-fee checkout on Fiber Network: a merchant creates a payment link and the customer pays a real Fiber invoice in seconds.

## Links

- **Live product:** https://quotes-christmas-copyright-hurricane.trycloudflare.com
- **Code & docs:** https://github.com/Alfonova-Node/fiberpay
- **Demo video:** `video/demo_fiberpay.mp4` (69s, narrated)

## Summary

FiberPay is a hosted checkout for merchants on Fiber. The dashboard creates an invoice; the checkout page shows a real Fiber invoice that any Fiber wallet can pay; the receipt appears the moment the payment settles. No simulated payments: the backend reads `get_invoice` from the merchant's Fiber node.

## Target audience

Small online merchants and digital-goods sellers in emerging markets who want instant settlement without card fees. Beachhead: Indonesian and Southeast Asian crypto merchants.

## Market / PMF

Card rails charge 2.9% + $0.30 and settle in days. Fiber settles in seconds for a fraction of a cent, which makes sub-$1 digital goods viable. Wedge: metered/digital goods; expansion: cross-border supplier payments.

## User acquisition

Nervos/CKB Telegram and Discord, Fiber wallet partnerships (JoyID, UTXO Global), free hosted tier for the first 50 merchants, Indonesian/English tutorials.

## Team

- Alfonova — full-stack and infrastructure (Fiber node, payments, frontend)

## Fiber technical breakdown

- Two Fiber nodes on CKB testnet (`fnn` v0.10.1): node A merchant (RPC 8227), node B demo customer (RPC 8237).
- A channel between them is `ChannelReady` with 400 CKB on the merchant side.
- RPCs used: `new_invoice`, `send_payment`, `get_invoice`, `open_channel`, `list_channels`, `node_info`.
- Backend: FastAPI + SQLite; Cloudflare Tunnel for the public URL.

## Roadmap

Now: checkout, invoice lifecycle, receipt, demo wallet. Next: webhooks/API keys, QR, multi-asset (RGB++/stablecoins), refunds. Later: bring-your-own-node onboarding, subscriptions, POS mode.

## Go-to-market

Free hosted tier → wallet partnerships → 0.5% or $9/month paid tier → cross-border supplier payments.

## AI allowance claim

$20 (coding assistance, narration, documentation drafting).
