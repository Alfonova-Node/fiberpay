from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1280, 720
BG = (11, 13, 16)
CARD = (20, 24, 29)
TXT = (232, 237, 242)
MUT = (139, 151, 163)
ACC = (140, 221, 0)
ACC2 = (0, 212, 170)
LINE = (36, 42, 49)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def base():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # subtle radial-ish glow blocks
    for i in range(30):
        r = 420 - i * 12
        if r <= 0: break
        d.ellipse([W - 200 - r, -180 - r // 2, W - 200 + r, -180 + r // 2], fill=(18 + i, 26 + i, 8))
    d.rectangle([0, 0, W, 6], fill=ACC)
    return im, d

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def draw_wrapped(d, text, f, x, y, maxw, fill=TXT, lh=None):
    lh = lh or (f.size + 10)
    for line in wrap(d, text, f, maxw):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y

def brand(d, x=70, y=52):
    d.rounded_rectangle([x, y, x + 34, y + 34], 10, fill=ACC)
    d.text((x + 48, y + 3), "FiberPay", font=font(FB, 26), fill=TXT)

def screenshot(path, box):
    im = Image.open(path).convert("RGB")
    tw, th = box
    im = im.resize((tw, th), Image.LANCZOS)
    frame = Image.new("RGB", (tw + 4, th + 4), LINE)
    frame.paste(im, (2, 2))
    return frame

def slide_title():
    im, d = base()
    brand(d)
    d.text((70, 250), "Instant checkout", font=font(FB, 72), fill=TXT)
    d.text((70, 335), "on Fiber.", font=font(FB, 72), fill=ACC)
    d.text((74, 440), "Near-zero fees. Seconds to settle. Any Fiber wallet can pay.", font=font(FR, 24), fill=MUT)
    d.text((74, 610), "CKB testnet  ·  Fiber v0.10.1  ·  Show Me the Use Case", font=font(FR, 18), fill=(95, 106, 117))
    return im

def slide_problem():
    im, d = base()
    brand(d)
    d.text((70, 150), "The problem with accepting payments", font=font(FB, 40), fill=TXT)
    # two cards
    for i, (title, big, sub, col) in enumerate([
        ("Card rails", "2.9% + 30¢", "and T+2 settlement", (255, 154, 154)),
        ("On-chain", "Slow + volatile", "fees spike when busy", (231, 211, 127)),
        ("FiberPay", "< 1¢ + seconds", "instant finality", ACC),
    ]):
        x = 70 + i * 390
        d.rounded_rectangle([x, 280, x + 350, 520], 18, fill=CARD, outline=LINE)
        d.text((x + 28, 310), title, font=font(FB, 24), fill=col)
        d.text((x + 28, 370), big, font=font(FB, 34), fill=TXT)
        d.text((x + 28, 425), sub, font=font(FR, 19), fill=MUT)
    d.text((70, 590), "Small merchants and digital-goods sellers lose margin on every ticket.", font=font(FR, 21), fill=MUT)
    return im

def slide_shot(path, kicker, title, caption, crop=None):
    im, d = base()
    brand(d)
    d.text((70, 120), kicker.upper(), font=font(FB, 15), fill=ACC)
    d.text((70, 145), title, font=font(FB, 38), fill=TXT)
    shot = screenshot(path, (880, 493))
    im.paste(shot, (200, 225))
    d.text((70, 655), caption, font=font(FR, 20), fill=MUT)
    return im

def slide_arch():
    im, d = base()
    brand(d)
    d.text((70, 130), "How it works", font=font(FB, 38), fill=TXT)
    # boxes
    boxes = [
        (70, 250, "Customer wallet", "pays a Fiber invoice", ACC2),
        (470, 250, "Fiber channel", "400 CKB inbound · HTLC", ACC),
        (870, 250, "Merchant node A", "receives instantly", ACC2),
        (270, 460, "FastAPI + SQLite", "invoice lifecycle · status", TXT),
        (670, 460, "Node B demo wallet", "sends the payment", MUT),
    ]
    for x, y, t, s, c in boxes:
        d.rounded_rectangle([x, y, x + 330, y + 120], 16, fill=CARD, outline=LINE)
        d.text((x + 24, y + 26), t, font=font(FB, 21), fill=c)
        d.text((x + 24, y + 62), s, font=font(FR, 16), fill=MUT)
    d.text((70, 630), "Real Fiber RPCs: new_invoice · send_payment · get_invoice · open_channel", font=font(FM, 16), fill=(120, 132, 145))
    return im

def slide_close():
    im, d = base()
    brand(d)
    d.text((70, 280), "FiberPay", font=font(FB, 64), fill=TXT)
    d.text((70, 360), "Built on Fiber.", font=font(FB, 44), fill=ACC)
    d.text((74, 450), "quotes-christmas-copyright-hurricane.trycloudflare.com", font=font(FM, 18), fill=MUT)
    return im

shots = "/root/fiberpay/video/shots"
frames = [
    (slide_title(), 6),
    (slide_problem(), 10),
    (slide_shot(f"{shots}/01_dashboard.png", "Merchant dashboard", "Create a payment in one click", "Amount, description, live status. Every invoice is real."), 11),
    (slide_shot(f"{shots}/02_checkout.png", "Checkout", "A real Fiber invoice", "Any Fiber wallet can pay it. The demo button uses a second node."), 13),
    (slide_shot(f"{shots}/03_receipt.png", "Settlement", "Paid in seconds", "The node reports settlement; the receipt shows the payment hash."), 10),
    (slide_arch(), 12),
    (slide_close(), 7.5345),
]
out = "/root/fiberpay/video/frames"
os.makedirs(out, exist_ok=True)
for i, (im, dur) in enumerate(frames):
    im.save(f"{out}/f{i:02d}.png")
with open(f"{out}/concat.txt", "w") as f:
    for i, (im, dur) in enumerate(frames):
        f.write(f"file 'f{i:02d}.png'\nduration {dur}\n")
    f.write("file 'f06.png'\n")
print("frames", len(frames), "total", sum(d for _, d in frames))
