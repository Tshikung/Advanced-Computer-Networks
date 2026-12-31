import json, os, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, networkx as nx
import fabric, traffic, loadbalancer, growth

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "04_Testing", "results")
os.makedirs(OUT, exist_ok=True)

g = fabric.build_fabric()
print("Oversubscription ratio (leaf):", round(fabric.oversubscription(), 2), ": 1")
a, b = "leaf1-srv1", "leaf4-srv1"
paths = fabric.ecmp_paths(g, a, b)
print(f"ECMP paths {a}->{b}: {len(paths)}"); [print("  ", " > ".join(p)) for p in paths]

fa = pd.DataFrame(fabric.failure_analysis(g)); print(fa.to_string(index=False)); fa.to_csv(f"{OUT}/failure_analysis.csv", index=False)
tm = traffic.traffic_model(); print(json.dumps(tm, indent=2)); json.dump(tm, open(f"{OUT}/traffic_model.json", "w"), indent=2)
lb = pd.DataFrame([loadbalancer.simulate(x) for x in ["round_robin", "random", "least_connections"]]); print(lb.to_string(index=False)); lb.to_csv(f"{OUT}/load_balancing.csv", index=False)
gr = growth.project(); print(gr.to_string(index=False)); gr.to_csv(f"{OUT}/growth.csv", index=False)

fig, ax = plt.subplots(figsize=(8, 5))
core = g.subgraph([n for n, d in g.nodes(data=True) if d["role"] != "server"])
pos = nx.multipartite_layout(nx.relabel_nodes(core, {n: n for n in core}), subset_key=lambda n: {"cloud_gateway":0,"firewall":1,"spine":2,"leaf":3}[core.nodes[n]["role"]]) if False else nx.spring_layout(core, seed=3)
nx.draw(core, pos, with_labels=True, node_color="#cfe2ff", ax=ax, font_size=8); fig.savefig(f"{OUT}/fabric_graph.png", dpi=150)
ax2 = gr.plot(x="year", y="total_gbps", marker="o", title="Projected bandwidth demand (Gbps)"); ax2.figure.savefig(f"{OUT}/growth.png", dpi=150)
