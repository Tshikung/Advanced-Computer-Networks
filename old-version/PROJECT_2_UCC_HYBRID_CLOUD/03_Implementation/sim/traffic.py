"""North-south vs east-west traffic model."""
import config as C

def traffic_model():
    ns_gbps = C.PEAK_USERS * C.MBPS_PER_USER_NS / 1000
    total = ns_gbps / (1 - C.EAST_WEST_RATIO)
    ew_gbps = total - ns_gbps
    fabric_cap = C.LEAVES * C.SPINES * C.LEAF_SPINE_GBPS
    return {"north_south_gbps": round(ns_gbps, 2), "east_west_gbps": round(ew_gbps, 2),
            "total_gbps": round(total, 2), "fabric_capacity_gbps": fabric_cap,
            "fabric_utilisation_pct": round(100 * (ew_gbps + ns_gbps) / fabric_cap, 1),
            "cloud_link_utilisation_pct": round(100 * (ns_gbps * 0.3) / C.CLOUD_LINK_GBPS, 1)}  # assumes 30% of NS goes to cloud: state/justify
