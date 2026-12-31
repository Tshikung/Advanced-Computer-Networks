"""Scalability projection: users, bandwidth, storage and leaf count over time."""
import math, pandas as pd
import config as C

def project():
    rows = []
    for y in range(C.YEARS + 1):
        users = C.PEAK_USERS * (1 + C.ANNUAL_USER_GROWTH) ** y
        ns = users * C.MBPS_PER_USER_NS / 1000
        total = ns / (1 - C.EAST_WEST_RATIO)
        storage = C.STORAGE_START_TB * (1 + C.ANNUAL_STORAGE_GROWTH) ** y
        cap_per_leaf = C.SPINES * C.LEAF_SPINE_GBPS
        leaves_needed = max(C.LEAVES, math.ceil(total / (cap_per_leaf * 0.6)))  # 60% target utilisation
        rows.append({"year": y, "users": int(users), "total_gbps": round(total, 1),
                     "storage_tb": round(storage, 1), "leaves_needed_at_60pct": leaves_needed})
    return pd.DataFrame(rows)
