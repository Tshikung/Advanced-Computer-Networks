import os, json, pandas as pd, firewall, nac, ids, risk
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "04_Testing", "results"); os.makedirs(OUT, exist_ok=True)
fm = firewall.full_matrix(); fm.to_csv(f"{OUT}/firewall_matrix.csv", index=False)
ft = firewall.run_tests(); print(ft.to_string(index=False)); ft.to_csv(f"{OUT}/firewall_tests.csv", index=False)
nt = nac.run_tests(); print(nt.to_string(index=False)); nt.to_csv(f"{OUT}/nac_tests.csv", index=False)
res, inc = ids.evaluate(ids.gen_logs()); print(json.dumps(res, indent=2)); print(inc.to_string(index=False))
json.dump(res, open(f"{OUT}/ids_results.json", "w"), indent=2); inc.to_csv(f"{OUT}/incident_classification.csv", index=False)
risk.score().to_csv(f"{OUT}/risk_ranked.csv", index=False)
print("FW pass:", (ft.result == "PASS").sum(), "/", len(ft), " NAC pass:", (nt.result == "PASS").sum(), "/", len(nt))
