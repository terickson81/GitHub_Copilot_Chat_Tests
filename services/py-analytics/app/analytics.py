import os, json
import requests
import statistics
from datetime import datetime, timedelta
import redis

r = redis.Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"))
ORDERS_API = os.getenv("ORDERS_API_BASE", "http://localhost:8080")

def cache_get(key):
    v = r.get(key)
    return json.loads(v) if v else None

def cache_set(key, value, ttl=60):
    r.setex(key, ttl, json.dumps(value))

def _fetch_orders(since_days=90):
    since = (datetime.utcnow() - timedelta(days=since_days)).date().isoformat()
    resp = requests.get(f"{ORDERS_API}/api/orders", params={"since": since}, timeout=5)
    resp.raise_for_status()
    return resp.json()

def compute_metrics(window_days=7):
    orders = _fetch_orders()
    by_day = {}
    for o in orders:
        d = o.get("createdAt") or o.get("created_at") or ""
        d = d[:10] if d else datetime.utcnow().date().isoformat()
        by_day.setdefault(d, {"count": 0, "sum": 0.0})
        amount = float(o.get("amount", 0))
        by_day[d]["count"] += 1
        by_day[d]["sum"] += amount
    keys = sorted(by_day.keys())
    last_n = keys[-window_days:] if len(keys) >= window_days else keys
    total = sum(by_day[d]["sum"] for d in last_n)
    count = sum(by_day[d]["count"] for d in last_n) or 1
    aov = total / count
    return {
        "window_days": window_days,
        "revenue_last_window": round(total, 2),
        "orders_last_window": count,
        "aov": round(aov, 2),
    }

def zscore_anomalies(z_threshold=2.0):
    orders = _fetch_orders()
    amounts = [float(o.get("amount", 0)) for o in orders]
    if len(amounts) < 5:
        return {"anomalies": []}
    mean = statistics.mean(amounts)
    stdev = statistics.pstdev(amounts)
    if not stdev or stdev == 0:
        # fallback: flag orders epsilon above mean
        eps = 1e-6
        anomalies = [
            {"order_id": o.get("id"), "amount": float(o.get("amount", 0)), "z": float("inf")}
            for o in orders if float(o.get("amount", 0)) > mean + eps
        ]
        return {"mean": mean, "stdev": stdev, "anomalies": anomalies}
    anomalies = []
    for o in orders:
        z = (float(o.get("amount", 0)) - mean) / stdev
        if abs(z) >= z_threshold:
            anomalies.append({"order_id": o.get("id"), "amount": float(o.get("amount", 0)), "z": z})
    return {"mean": mean, "stdev": stdev, "anomalies": anomalies}
