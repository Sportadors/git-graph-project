import subprocess
import networkx as nx
import matplotlib.pyplot as plt

# Step 1: Get Git log
# %h = commit hash, %p = parent hashes, %s = commit message
log_output = subprocess.check_output(
    ["git", "log", "--pretty=format:%h %p %s"], text=True
)

# Step 2: Parse commits into edges and labels
edges = []
labels = {}

for line in log_output.splitlines():
    parts = line.split()
    commit = parts[0]             # first part is commit hash
    parents = parts[1:-1]         # middle part(s) are parent hash(es)
    message = parts[-1]            # last part is commit message

    labels[commit] = message
    for p in parents:
        edges.append((p, commit))  # parent -> child

# Step 3: Create directed graph
G = nx.DiGraph()
G.add_edges_from(edges)

# Step 4: Draw the graph
plt.figure(figsize=(10, 6))
nx.draw(
    G,
    with_labels=True,
    labels=labels,
    node_color="lightblue",
    node_size=2500,
    font_size=10,
    arrows=True
)
plt.title("Git Commit Graph")
plt.savefig("git_graph.png")  # save as PNG
print("Graph saved as git_graph.png")
plt.figure(figsize=(10, 6))
nx.draw(
    G,
    with_labels=True,
    labels=labels,
    node_color="lightblue",
    node_size=2500,
    font_size=10,
    arrows=True
)
plt.savefig("git_graph.png")  # saves the graph as an image file
print("Graph saved as git_graph.png")
