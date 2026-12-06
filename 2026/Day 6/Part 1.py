import networkx as nx


with open("Input.txt", "tr") as F:
    connections = F.read().splitlines()

g = nx.Graph()
for connection in connections:
    node, others = connection.split("-")
    others = others.split(",")
    for o in others:
        g.add_edge(node, o)

degree_2_nodes = [n for n, d in g.degree() if d == 2]
degree_4_nodes = [n for n, d in g.degree() if d == 4]

def check_middle(node):
    distances = []
    for other in degree_2_nodes:
        try:
            distance = nx.shortest_path_length(g, source=node, target=other)
            distances.append(distance)
        except nx.NetworkXNoPath:
            break
    if (len(distances) == len(degree_2_nodes)) and (len(set(distances)) == 1):
        return True
    return False

for n in degree_4_nodes:
    if check_middle(n):
        print(n)
        break