"""Spine-leaf fabric model with ECMP and link/node failure analysis."""
import itertools
import networkx as nx
import config as C

def build_fabric():
    g = nx.Graph()
    spines = [f"spine{i+1}" for i in range(C.SPINES)]
    leaves = [f"leaf{i+1}" for i in range(C.LEAVES)]
    for s in spines: g.add_node(s, role="spine")
    for l in leaves: g.add_node(l, role="leaf")
    for s, l in itertools.product(spines, leaves):
        g.add_edge(s, l, gbps=C.LEAF_SPINE_GBPS)
    for l in leaves:
        for k in range(C.SERVERS_PER_LEAF):
            h = f"{l}-srv{k+1}"
            g.add_node(h, role="server")
            g.add_edge(l, h, gbps=C.SERVER_LEAF_GBPS)
    for b in leaves[:C.BORDER_LEAVES]:
        g.add_node(f"fw-{b}", role="firewall"); g.add_edge(b, f"fw-{b}", gbps=C.LEAF_SPINE_GBPS)
    g.add_node("cloud-gw", role="cloud_gateway")
    for b in leaves[:C.BORDER_LEAVES]:
        g.add_edge(f"fw-{b}", "cloud-gw", gbps=C.CLOUD_LINK_GBPS)
    return g

def ecmp_paths(g, src, dst):
    return list(nx.all_shortest_paths(g, src, dst))

def failure_analysis(g):
    """Remove each spine / each leaf-spine link; report whether server pairs stay connected and path counts."""
    servers = [n for n, d in g.nodes(data=True) if d["role"] == "server"]
    pairs = [(a, b) for a, b in itertools.combinations(servers, 2)
             if a.split("-")[0] != b.split("-")[0]]
    rows = []
    def check(label, h):
        ok = sum(nx.has_path(h, a, b) for a, b in pairs)
        rows.append({"scenario": label, "reachable_pairs": ok, "total_pairs": len(pairs),
                     "pct": round(100 * ok / len(pairs), 1)})
    check("baseline", g)
    for n, d in g.nodes(data=True):
        if d["role"] == "spine":
            h = g.copy(); h.remove_node(n); check(f"{n} fails", h)
    for u, v, in g.edges():
        if g.nodes[u]["role"] in ("spine", "leaf") and g.nodes[v]["role"] in ("spine", "leaf"):
            h = g.copy(); h.remove_edge(u, v); check(f"link {u}-{v} fails", h)
    return rows

def oversubscription():
    down = C.SERVERS_PER_LEAF * C.SERVER_LEAF_GBPS
    up = C.SPINES * C.LEAF_SPINE_GBPS
    return down / up
