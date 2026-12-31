"""Synthetic traffic logs + signature and anomaly detection + IPS response + incident classification."""
import numpy as np, pandas as pd

rng = np.random.default_rng(42)

def gen_logs(n=2000):
    df = pd.DataFrame({
        "src": [f"10.1.{rng.integers(20,40)}.{rng.integers(2,250)}" for _ in range(n)],
        "dst_port": rng.choice([80, 443, 53, 22], n, p=[.1, .7, .15, .05]),
        "bytes": rng.normal(5000, 1500, n).clip(100),
        "conn_per_min": rng.poisson(8, n),
        "failed_logins": rng.poisson(0.1, n),
        "label": "normal"})
    # inject attacks
    scan = df.sample(30, random_state=1).index
    df.loc[scan, ["conn_per_min", "label"]] = [rng.integers(150, 400, 30), "port_scan"] if False else [200, "port_scan"]
    brute = df.sample(25, random_state=2).index
    df.loc[brute, ["failed_logins", "dst_port", "label"]] = [30, 22, "ssh_bruteforce"]
    exfil = df.sample(15, random_state=3).index
    df.loc[exfil, ["bytes", "label"]] = [900000, "exfiltration"]
    mal = df.sample(10, random_state=4).index
    df.loc[mal, ["dst_port", "label"]] = [4444, "malware_c2"]   # known bad port: signature
    return df

def signature_detect(df):
    s = pd.Series("", index=df.index)
    s[(df.dst_port == 22) & (df.failed_logins >= 10)] = "ssh_bruteforce"
    s[df.dst_port == 4444] = "malware_c2"
    s[df.conn_per_min >= 100] = "port_scan"
    return s

def anomaly_detect(df, z=4.0):
    flags = pd.Series(False, index=df.index)
    for col in ["bytes", "conn_per_min", "failed_logins"]:
        zs = (df[col] - df[col].mean()) / df[col].std()
        flags |= zs.abs() > z
    return flags

SEVERITY = {"malware_c2": "P1", "exfiltration": "P1", "ssh_bruteforce": "P2", "port_scan": "P3"}
IPS_ACTION = {"P1": "block IP at firewall + quarantine VLAN + page on-call",
              "P2": "block IP temporarily + alert SOC",
              "P3": "rate-limit + log + alert", "P4": "log only"}

def evaluate(df):
    sig = signature_detect(df); anom = anomaly_detect(df)
    attack = df.label != "normal"
    sig_hit = sig != ""
    res = {
        "attacks_total": int(attack.sum()),
        "signature_detected": int((sig_hit & attack).sum()),
        "signature_false_pos": int((sig_hit & ~attack).sum()),
        "anomaly_detected": int((anom & attack).sum()),
        "anomaly_false_pos": int((anom & ~attack).sum()),
        "combined_detected": int(((sig_hit | anom) & attack).sum()),
        "combined_false_pos": int(((sig_hit | anom) & ~attack).sum()),
    }
    missed = df[attack & ~(sig_hit | anom)].label.value_counts().to_dict()
    res["missed_by_both"] = missed
    cls = df[attack].label.map(SEVERITY).fillna("P3")
    incidents = pd.DataFrame({"type": df[attack].label, "severity": cls}).value_counts().reset_index(name="count")
    incidents["ips_response"] = incidents.severity.map(IPS_ACTION)
    return res, incidents
