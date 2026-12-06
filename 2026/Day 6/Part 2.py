import networkx as nx


with open("Input.txt", "tr") as F:
    connections = F.read().splitlines()

g = nx.Graph()
for connection in connections:
    node, others = connection.split("-")
    node = int(node)
    others = [int(x) for x in others.split(",")]
    for o in others:
        g.add_edge(node, o)

def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def on_line(node, target):
    distances = {other:nx.shortest_path_length(g, source=other, target=target) for other in g.neighbors(node)}
    freq = {val: list(distances.values()).count(val) for val in set(distances.values())}
    smallest_distance = min(distances.values())
    if freq[smallest_distance] == 1:
        return True, min(distances, key=distances.get)
    return False, None

top_left = next(n for n, d in g.degree() if d == 2)
rightwards, downwards = [[n] for n in g.neighbors(top_left)]

for direction in [rightwards, downwards]:
    while True:
        distance = nx.shortest_path_length(g, source=direction[-1], target=top_left)
        for n in g.neighbors(direction[-1]):
            if nx.shortest_path_length(g, source=n, target=top_left) < distance:
                continue
            if not on_line(n, top_left)[0]:
                continue
            direction.append(n)
            break
        else:
            break

positions = {
    top_left: (0, 0),
    **{n: (i, 0) for i, n in enumerate(rightwards, start=1)},
    **{n: (0, i) for i, n in enumerate(downwards, start=1)}
}
remaining_nodes = set(g.nodes()) - set(positions.keys())
for node in remaining_nodes:
    if node in positions:
        continue
    closest_top = min(rightwards, key=lambda x: nx.shortest_path_length(g, source=node, target=x))
    dist_top = nx.shortest_path_length(g, source=node, target=closest_top)
    closest_left = min(downwards, key=lambda x: nx.shortest_path_length(g, source=node, target=x))
    dist_left = nx.shortest_path_length(g, source=node, target=closest_left)
    positions[node] = (dist_top, dist_left)

positions_to_validate = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
}
candidate_offset = (positions_to_validate[1][0] - positions[1][0], positions_to_validate[1][1] - positions[1][1])
positions = {n: (p[0] + candidate_offset[0], p[1] + candidate_offset[1]) for n, p in positions.items()}

def rotate_grid(around): # 90 degrees clockwise
    return {n: (around[0] + p[1] - around[1], around[1] - p[0] + around[0]) for n, p in positions.items()}

if all(positions[n] == positions_to_validate[n] for n in positions_to_validate):
    print(positions[2026])
else:
    for _ in range(3):
        positions = rotate_grid(positions[1])
        if all(positions[n] == positions_to_validate[n] for n in positions_to_validate):
            print(positions[2026])
            break
    else:
        raise Exception("Could not find correct orientation of grid")