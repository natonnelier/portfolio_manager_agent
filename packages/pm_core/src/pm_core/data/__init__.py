"""Data pipeline: raw sources -> cleaned, aligned series -> price tensor X_t.

Planned modules (docs/features/data-pipeline.md):
- sources/: adapters for underlying equity history, xStocks price-data API, Ondo, x402 oracle.
- calendar.py: aligns 24/7 token prices with exchange trading hours.
- cleaning.py: deterministic gap filling and late-listing masks (no survivorship bias).
- tensor.py: builds X_t with shape (features=3, assets=m, window=n), normalised by v_t.
- store.py: versioned Parquet storage under data/.
"""
