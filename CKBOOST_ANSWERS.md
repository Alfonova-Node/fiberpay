# CKBoost Submission Answers — FiberPay

> Copy each block into the matching field. Markdown is supported. Replace `@<handle>` with your Telegram handle.

## Telegram handle
`@<handle>` (solo team; add teammates' handles if any)

## Email address
monichawellagady@gmail.com

## Elevator pitch
FiberPay is a hosted checkout for merchants on Fiber Network. A merchant creates a payment link in one click and a customer pays a real Fiber invoice from any Fiber wallet in seconds, with near-zero fees and no custody. It is for small digital-goods merchants in emerging markets who lose margin on card fees and settlement delays.

## Demo video link
https://fiberpay.alfonodes.cc.cd/static/demo_fiberpay.mp4

Backup: https://raw.githubusercontent.com/Alfonova-Node/fiberpay/master/video/demo_fiberpay.mp4

The video walks through: dashboard → create a 0.5 CKB invoice → checkout page with a real Fiber invoice → demo wallet pays → receipt with payment hash. The only mocked step is the demo wallet button (it uses our second Fiber node); any real Fiber wallet can pay the same invoice.

## Hosted demo
https://fiberpay.alfonodes.cc.cd

1. Open the dashboard and create a payment (amount + description).
2. Open the generated pay link. The invoice comes from our merchant Fiber node.
3. Click “Pay with demo wallet” to settle it from our second node.
4. The page flips to “Payment received” with the payment hash.

The demo wallet is the only stand-in; the invoice, channel and settlement are real Fiber testnet operations.

## What works now and what comes next
Works today: invoice creation, real Fiber settlement end-to-end, live status, receipt, demo wallet, hosted UI, and two Fiber nodes on CKB testnet. Mocked or incomplete: demo payment uses our own second node; no merchant accounts/API keys, webhooks, multi-asset, or KYC yet. Next: webhooks and API keys, QR codes, bring-your-own-node onboarding, RGB++/stablecoin support, refunds, and a merchant pilot. Since Quest 2 we fixed status detection by querying `get_invoice` on the payee node and verified settlement with real payment hashes.

## Team members
Team members: Alfonova (solo). N/A for changes from the Registration quest. I cover product, backend, Fiber node operations, frontend and documentation. If I add a teammate, the first gap to fill is growth and merchant partnerships.

## Team name
Alfonova

## What are you building, who is it for, and what will users be able to do with it?
FiberPay is a hosted checkout for merchants on Fiber Network. A merchant creates a payment link in one click; the customer opens the checkout page and pays a real Fiber invoice with any Fiber wallet; the merchant sees settlement in seconds. Users can create invoices, share payment links, watch live status, and get a receipt with the payment hash.

## Problem or pain point
Small merchants and digital-goods sellers lose 2.9% + $0.30 on every card payment and wait days for settlement. Cross-border payments lose another 3–8% in FX and intermediary fees. Crypto checkout today is worse: customers must install a wallet, pick a chain and copy a long address, so most abandon. For sub-$1 digital goods, card minimums make the economics impossible. Today people use custodial processors, manual bank transfers, or ask customers to send on-chain and wait minutes for confirmation.

## Main benefit / outcome
Merchants accept payments instantly with near-zero fees, and customers pay with any Fiber wallet in seconds. No custody, no chargebacks, no waiting for settlement.

## Target audience
Small online merchants and creators selling digital goods (API credits, subscriptions, files, community access) in Southeast Asia and other emerging markets, plus crypto-native marketplaces and game economies that need metered, low-ticket billing. Not for large enterprises that need card chargebacks or same-day fiat payouts, and not for customers who only hold fiat and have no wallet.

## Research, TAM / SAM / SOM
Research so far: conversations with crypto merchants in Indonesian CKB/Nervos communities, analysis of card pricing (2.9% + $0.30), cross-border fee benchmarks (3–8%), and checkout-abandonment patterns for crypto payments.

Assumptions (directional, not validated): TAM = global digital payments processed by crypto-accepting merchants (hundreds of billions USD/yr). SAM = crypto-accepting small merchants and creators in Southeast Asia (tens of billions). SOM = digital-goods merchants reachable through Nervos/Fiber wallets in year 1 (tens of millions processed). At 0.5% take rate, SOM of $50M/yr implies ~$250k/yr revenue. Each number is an assumption to be tightened with merchant interviews and pilot data.

## Competition and differentiation
Alternatives: Stripe/PayPal (cards, high fees, delayed settlement), BitPay/Coinbase Commerce (custodial, multi-chain, ~1% fees, slower), BTCPay Server (self-hosted, complex, Lightning-focused), and manual transfers. FiberPay differentiates with Fiber's channel model: instant finality, sub-cent fees, no custody, one rail. Now is a good time because Fiber has wallet support and mature testnet tooling. The code is easy to copy; merchant distribution and channel liquidity are not.

## Adoption evidence
Assumptions: merchants already accepting crypto care about fees and speed; digital-goods buyers already have wallets. Signals to watch: invoice→paid conversion, repeat merchants, average ticket, and payments from wallets other than our demo wallet. During the hackathon we validated the end-to-end flow with real testnet payments; there is no production merchant data yet.

## Real-world testing / validation
During the hackathon we ran two Fiber nodes on CKB testnet, opened a channel, issued real invoices and settled real payments end-to-end (payment hash 0xbe5f6a5b6a4c222eadcb078b5e672a5c3bc4962161423fa03feb0041d6370d2d). We also tested the hosted checkout through a public tunnel and observed settlement in seconds. No external merchant pilot yet.

## Go-to-market / user acquisition
Launch in Nervos/CKB Telegram and Discord; partner with Fiber wallets (JoyID, UTXO Global) for a “Pay with Fiber” button; free hosted tier for the first 50 merchants; Indonesian/English tutorials; onboard merchants through the CKB builder community. Onboarding: open the dashboard → create an invoice → share the link. The customer needs no account, no app install beyond a wallet, and sees a clear receipt.

## Revenue model and sustainability
0.5% per transaction or $9/month for the hosted tier; free for the first 50 merchants. Costs: VPS, CKB cell rent, and channel liquidity. At $1M monthly volume, 0.5% = $5k/month, which covers infrastructure. Assumptions: merchants stay for instant settlement; no token incentives required. Main risks: liquidity cost and CKB price volatility.

## Fiber use and system design
FiberPay uses Fiber as the settlement rail. The merchant node issues invoices with `new_invoice`; the customer wallet pays with `send_payment`; the backend watches `get_invoice` on the merchant node and marks the invoice paid when the HTLC settles. Channels provide inbound liquidity; our demo channel is `ChannelReady` with 400 CKB on the merchant side. Flow: merchant creates invoice → customer pays → Fiber routes the HTLC → merchant node settles → dashboard and receipt update. `node_info` and `list_channels` cover health and liquidity.

## Technical implementation and roadmap
Stack: FastAPI, SQLite, vanilla HTML/JS, Cloudflare Tunnel, two `fnn` v0.10.1 nodes on CKB testnet. Fiber RPCs used: `new_invoice`, `send_payment`, `get_invoice`, `open_channel`, `list_channels`, `node_info`. Working: invoice creation, real settlement, receipt, demo wallet, hosted UI. Incomplete/mocked: the demo pay button uses our second node rather than a customer wallet; no webhooks/API keys, multi-asset, or production KYC yet. Next: webhooks, QR codes, merchant API keys, bring-your-own-node onboarding, and RGB++/stablecoin support.

## Security, regulation and key risks
Security: private keys live in 0600 files outside the app; invoices are idempotent by payment hash; risks include node downtime, liquidity exhaustion and invoice replay. Regulatory: crypto payment services may require licensing in Indonesia (Bappebti/OJK) and elsewhere; FiberPay is a merchant tool and never custodies customer funds. We would need local counsel on AML/KYC, tax reporting and stablecoin rules. Other risks: CKB price volatility, channel liquidity cost, and dependence on Fiber node reliability.
