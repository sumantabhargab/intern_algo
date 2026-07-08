import networkx as nx
import matplotlib.pyplot as plt

# Number of vertices
n = 15

# Probability of edge creation
p = 0.25

# Erdős–Rényi random graph
G = nx.erdos_renyi_graph(n, p)

print("Vertices:", G.number_of_nodes())
print("Edges:", G.number_of_edges())

print("\nDegree of each node:")
for node, degree in G.degree():
    print(f"Node {node}: {degree}")

# Draw graph
plt.figure(figsize=(8,6))
nx.draw_networkx(
    G,
    with_labels=True,
    node_color="skyblue",
    edge_color="gray",
    node_size=600
)
plt.title("Random Graph G(n,p)")
plt.show()