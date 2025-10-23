import subprocess
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# -------------------------------
# Step 1: Build Git DAG
# -------------------------------
log_output = subprocess.check_output(
    ["git", "log", "--pretty=format:%h %p %s"], text=True
)

edges = []
labels = {}

for line in log_output.splitlines():
    parts = line.split()
    commit = parts[0]
    parents = parts[1:-1]
    message = " ".join(parts[-1:])  # commit message
    labels[commit] = commit
    for p in parents:
        edges.append((p, commit))  # parent -> child

G = nx.DiGraph()
G.add_edges_from(edges)

# -------------------------------
# Step 2: BFS / DFS functions
# -------------------------------
def bfs_descendants(G, start):
    visited = set()
    queue = deque([start])
    result = []
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            result.append(node)
            queue.extend(G.successors(node))
    return result

def dfs_ancestors(G, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    for parent in G.predecessors(start):
        if parent not in visited:
            dfs_ancestors(G, parent, visited)
    return visited

# -------------------------------
# Step 3: Topological Sort
# -------------------------------
topo_order = list(nx.topological_sort(G))

# -------------------------------
# Step 4: Lowest Common Ancestor
# -------------------------------
def lowest_common_ancestor(G, commit1, commit2):
    ancestors1 = dfs_ancestors(G, commit1)
    ancestors2 = dfs_ancestors(G, commit2)
    common = ancestors1 & ancestors2
    # Pick farthest from root (largest topo index)
    topo_index = {c:i for i,c in enumerate(nx.topological_sort(G))}
    lca = max(common, key=lambda x: topo_index[x])
    return lca

# -------------------------------
# Step 5: User Inputs
# -------------------------------
start_commit = input("Enter commit for BFS/DFS: ").strip()
lca_c1 = input("Enter first commit for LCA: ").strip()
lca_c2 = input("Enter second commit for LCA: ").strip()

# -------------------------------
# Step 6: Compute
# -------------------------------
ancestors = dfs_ancestors(G, start_commit)
descendants = bfs_descendants(G, start_commit)
lca_commit = lowest_common_ancestor(G, lca_c1, lca_c2)

print("\nAncestors (DFS):", ancestors)
print("Descendants (BFS):", descendants)
print("Topological Order:", topo_order)
print(f"Lowest Common Ancestor of {lca_c1} and {lca_c2}: {lca_commit}")

# -------------------------------
# Step 7: Visualize Graph
# -------------------------------
plt.figure(figsize=(12, 6))
color_map = []

for node in G.nodes():
    if node == lca_commit:
        color_map.append("red")          # highlight LCA
    elif node in ancestors:
        color_map.append("green")        # ancestors of BFS commit
    elif node in descendants:
        color_map.append("blue")         # descendants of BFS commit
    else:
        color_map.append("lightgray")    # other commits

nx.draw(
    G,
    with_labels=True,
    labels=labels,
    node_color=color_map,
    node_size=2000,
    font_size=10,
    arrows=True
)

plt.title("Git Commit Graph (Green=Ancestors, Blue=Descendants, Red=LCA)")
plt.tight_layout()
plt.savefig("git_analysis_graph.png")
print("\nGraph saved as git_analysis_graph.png")
