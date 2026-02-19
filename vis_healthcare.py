import rdflib
import networkx as nx
import matplotlib.pyplot as plt


g = rdflib.Graph()
g.parse("aligned_output.ttl", format="turtle")

G = nx.DiGraph()


max_triples = 15
count = 0

for s, p, o in g:
    
    if "Electric_Vehicle" in str(s):
        G.add_edge(str(s), str(o), label=str(p).split("/")[-1])
        count += 1
    
    if count >= max_triples:
        break

plt.figure(figsize=(18, 14))


pos = nx.spring_layout(G, k=1.5, iterations=120)


node_colors = []
for node in G.nodes():
    if "Electric_Vehicle" in node:
        node_colors.append("skyblue")  # Dataset EV
    else:
        node_colors.append("orange")   # Attributes


nx.draw_networkx_nodes(G, pos,
                       node_color=node_colors,
                       node_size=1500)

nx.draw_networkx_edges(G, pos,
                       arrows=True,
                       arrowstyle='-|>',
                       arrowsize=25)

short_labels = {n: n.split("/")[-1][:25] for n in G.nodes()}

nx.draw_networkx_labels(G, pos,
                        labels=short_labels,
                        font_size=11,
                        font_weight="bold")

edge_labels = nx.get_edge_attributes(G, 'label')
nx.draw_networkx_edge_labels(G, pos,
                             edge_labels=edge_labels,
                             font_size=10)

plt.title("EV_Healthcare_Train RDF Subgraph", fontsize=20)
plt.axis("off")
plt.tight_layout()

plt.savefig("EV_Healthcare_Train_Graph.png", dpi=300)
plt.show()
