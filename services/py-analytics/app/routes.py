from fastapi import APIRouter, Query
from .analytics import compute_metrics, zscore_anomalies, cache_get, cache_set

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/metrics")
def metrics(window_days: int = Query(7, ge=1, le=90)):
    cache_key = f"metrics:{window_days}"
    cached = cache_get(cache_key)
    if cached:
        return cached
    data = compute_metrics(window_days=window_days)
    cache_set(cache_key, data, ttl=60)
    return data

@router.get("/anomalies")
def anomalies(z: float = Query(2.0, gt=0)):
    return zscore_anomalies(z_threshold=z)
