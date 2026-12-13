import os, sqlite3, time, uuid, json
from contextlib import closing
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import requests

FNN_A = os.environ.get("FNN_A", "http://127.0.0.1:8227")
FNN_B = os.environ.get("FNN_B", "http://127.0.0.1:8237")
CURRENCY = os.environ.get("CURRENCY", "Fibt")
DB = os.environ.get("FIBERPAY_DB", "/root/fiberpay/fiberpay.db")
BASE_URL = os.environ.get("BASE_URL", "http://127.0.0.1:8900")

app = FastAPI(title="FiberPay")

def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with closing(db()) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS invoices(
            id TEXT PRIMARY KEY, amount_ckb REAL, amount_shannons INTEGER,
            description TEXT, invoice TEXT, payment_hash TEXT, status TEXT,
            created_at INTEGER, paid_at INTEGER)""")
        conn.commit()

init_db()

def rpc(url, method, params):
    r = requests.post(url, json={"id": 1, "jsonrpc": "2.0", "method": method, "params": params}, timeout=15)
    r.raise_for_status()
    data = r.json()
    if "error" in data:
        raise RuntimeError(data["error"].get("message", str(data["error"])))
    return data.get("result")

def invoice_status(payment_hash):
    if not payment_hash:
        return "pending"
    try:
        inv = rpc(FNN_A, "get_invoice", [{"payment_hash": payment_hash}])
    except Exception:
        inv = None
    if inv:
        s = (inv.get("status") or "").lower()
        if s == "paid":
            return "paid"
        if s in ("cancelled", "expired"):
            return "failed"
        return "pending"
    try:
        p = rpc(FNN_A, "get_payment", [{"payment_hash": payment_hash}])
    except Exception:
        return "pending"
    if not p:
        return "pending"
    s = (p.get("status") or "").lower()
    if s == "success":
        return "paid"
    if s == "failed":
        return "failed"
    if s in ("created", "inflight"):
        return "processing"
    return "pending"

@app.post("/api/invoices")
async def create_invoice(req: Request):
    body = await req.json()
    try:
        amount_ckb = float(body.get("amount_ckb", 0))
    except Exception:
        raise HTTPException(400, "invalid amount")
    if amount_ckb <= 0 or amount_ckb > 1000:
        raise HTTPException(400, "amount must be between 0 and 1000 CKB")
    desc = str(body.get("description", "FiberPay invoice"))[:200]
    shannons = int(round(amount_ckb * 100_000_000))
    res = rpc(FNN_A, "new_invoice", [{
        "amount": hex(shannons), "currency": CURRENCY,
        "description": desc, "expiry": "0xe10"
    }])
    inv = res["invoice_address"]
    ph = (res.get("invoice") or {}).get("data", {}).get("payment_hash")
    iid = uuid.uuid4().hex[:12]
    with closing(db()) as conn:
        conn.execute("INSERT INTO invoices VALUES(?,?,?,?,?,?,?,?,?)",
                     (iid, amount_ckb, shannons, desc, inv, ph, "pending", int(time.time()), None))
        conn.commit()
    return {"id": iid, "invoice": inv, "pay_url": f"{BASE_URL}/pay/{iid}", "payment_hash": ph}

@app.get("/api/invoices")
def list_invoices():
    with closing(db()) as conn:
        rows = conn.execute("SELECT * FROM invoices ORDER BY created_at DESC LIMIT 50").fetchall()
    out = []
    for r in rows:
        st = invoice_status(r["payment_hash"])
        if st == "paid" and r["status"] != "paid":
            with closing(db()) as conn:
                conn.execute("UPDATE invoices SET status='paid', paid_at=? WHERE id=?", (int(time.time()), r["id"]))
                conn.commit()
        out.append({**dict(r), "live_status": st})
    return out

@app.get("/api/invoices/{iid}")
def get_invoice(iid: str):
    with closing(db()) as conn:
        r = conn.execute("SELECT * FROM invoices WHERE id=?", (iid,)).fetchone()
    if not r:
        raise HTTPException(404, "not found")
    st = invoice_status(r["payment_hash"])
    if st == "paid" and r["status"] != "paid":
        with closing(db()) as conn:
            conn.execute("UPDATE invoices SET status='paid', paid_at=? WHERE id=?", (int(time.time()), iid))
            conn.commit()
    return {**dict(r), "live_status": st}

@app.post("/api/demo-pay/{iid}")
def demo_pay(iid: str):
    with closing(db()) as conn:
        r = conn.execute("SELECT * FROM invoices WHERE id=?", (iid,)).fetchone()
    if not r:
        raise HTTPException(404, "not found")
    res = rpc(FNN_B, "send_payment", [{"invoice": r["invoice"]}])
    return {"payment_hash": res.get("payment_hash"), "status": res.get("status")}

@app.get("/", response_class=HTMLResponse)
def index():
    return open("/root/fiberpay/static/index.html").read()

@app.get("/pay/{iid}", response_class=HTMLResponse)
def pay_page(iid: str):
    return open("/root/fiberpay/static/pay.html").read().replace("{{ID}}", iid)

app.mount("/static", StaticFiles(directory="/root/fiberpay/static"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8900)
