import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# -------------------------------
# Step 0: Create a complex simulated Git graph
# -------------------------------
G = nx.DiGraph()

# Fake commit hashes
commits = [
    "a1b2c3d", "b2c3d4e", "c3d4e5f", "d4e5f6g", "e5f6g7h",
    "f6g7h8i", "g7h8i9j", "h8i9j0k", "i9j0k1l", "j0k1l2m",
    "k1l2m3n", "l2m3n4o", "m3n4o5p", "n4o5p6q", "o5p6q7r"
]

# Edges: parent -> child
edges = [
    ("a1b2c3d", "b2c3d4e"),
    ("b2c3d4e", "c3d4e5f"),
    ("b2c3d4e", "d4e5f6g"),      # branch
    ("c3d4e5f", "e5f6g7h"),
    ("d4e5f6g", "f6g7h8i"),
    ("e5f6g7h", "g7h8i9j"),
    ("f6g7h8i", "g7h8i9j"),      # merge
    ("g7h8i9j", "h8i9j0k"),
    ("h8i9j0k", "i9j0k1l"),
    ("i9j0k1l", "j0k1l2m"),
    ("j0k1l2m", "k1l2m3n"),
    ("k1l2m3n", "l2m3n4o"),
    ("l2m3n4o", "m3n4o5p"),
    ("m3n4o5p", "n4o5p6q"),
    ("n4o5p6q", "o5p6q7r")
]

G.add_edges_from(edges)

# Labels: commit hash + fake messages
labels = {c: f"{c}\nmsg_{c[-3:]}" for c in commits}

# -------------------------------
# Step 1: BFS / DFS functions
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
# Step 2: Topological Sort
# -------------------------------
topo_order = list(nx.topological_sort(G))

# -------------------------------
# Step 3: Lowest Common Ancestor
# -------------------------------
def lowest_common_ancestor(G, commit1, commit2):
    ancestors1 = dfs_ancestors(G, commit1)
    ancestors2 = dfs_ancestors(G, commit2)
    common = ancestors1 & ancestors2
    topo_index = {c:i for i,c in enumerate(nx.topological_sort(G))}
    lca = max(common, key=lambda x: topo_index[x])
    return lca

# -------------------------------
# Step 4: User Inputs
# -------------------------------
print("Available commits:", commits)
start_commit = input("Enter commit for BFS/DFS: ").strip()
lca_c1 = input("Enter first commit for LCA: ").strip()
lca_c2 = input("Enter second commit for LCA: ").strip()

# -------------------------------
# Step 5: Compute Traversals and LCA
# -------------------------------
ancestors = dfs_ancestors(G, start_commit)
descendants = bfs_descendants(G, start_commit)
lca_commit = lowest_common_ancestor(G, lca_c1, lca_c2)

print("\nAncestors (DFS):", ancestors)
print("Descendants (BFS):", descendants)
print("Topological Order:", topo_order)
print(f"Lowest Common Ancestor of {lca_c1} and {lca_c2}: {lca_commit}")

# -------------------------------
# Step 6: Visualize Graph
# -------------------------------
plt.figure(figsize=(14, 8))
color_map = []

for node in G.nodes():
    if node == lca_commit:
        color_map.append("red")          # LCA
    elif node in ancestors:
        color_map.append("green")        # ancestors
    elif node in descendants:
        color_map.append("blue")         # descendants
    else:
        color_map.append("lightgray")    # other commits

nx.draw(
    G,
    with_labels=True,
    labels=labels,
    node_color=color_map,
    node_size=2500,
    font_size=10,
    arrows=True
)

plt.title("Simulated Git Commit Graph\nGreen=Ancestors, Blue=Descendants, Red=LCA")
plt.tight_layout()
plt.savefig("complex_git_graph.png")
print("\nGraph saved as complex_git_graph.png")
