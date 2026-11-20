import math, random

class RoadGraph:
    """
        Initalize the adjacency list and coordinates.
    """
    def __init__(self, total_nodes):
        self.adj = [[] for _ in range(total_nodes)]
        self.coords = [None] * total_nodes

    """
        Get the total number of nodes in the graph.
    """
    def get_total_nodes(self):
        return len(self.adj)
    
    """
        Helper function to add an undirected edge
    """
    def add_edge(self, u, v, w):
        self.adj[u].append((v,w))
        self.adj[v].append((u,w))

"""
    Helper function to find the parent of a node.
"""
def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

"""
    Helper function to flatten the 2D coordinates into a node ID.
"""
def get_idx(r, c, cols):
    return r * cols + c

"""
    Builds a random, connected road network.
"""
def make_road_graph(rows, cols, seed, drop_prob=0.2, jitter=0.3):
    # Set seed and initalize road network.
    graph_seed = random.Random(seed)
    graph = RoadGraph(rows * cols)
    for r in range(rows):
        for c in range(cols):
            # Plot the nodes with jitter applied in the x and y directions to simulate a more realistic road network.
            graph.coords[get_idx(r, c, cols)] = (c + graph_seed.uniform(-jitter, jitter), 
                                                 r + graph_seed.uniform(-jitter, jitter))

    candidates = []

    for r in range(rows):
        for c in range(cols):
            # Every node may connect to its right or lower neighbours.
            # Every road is listed once, since the left and upper neighbours are taken
            # by the neighbour's own right and lower neighbours.
            if c + 1 < cols:
                candidates.append((get_idx(r,c, cols), get_idx(r, c + 1, cols)))

            if r + 1 < rows:
                candidates.append((get_idx(r,c, cols), get_idx(r + 1, c, cols)))

    # Randomizes the order in which the roads are considers.
    graph_seed.shuffle(candidates)

    # Every node starts in its own component.
    parent = list(range(rows * cols))

    for u, v in candidates:
        # Tracks which nodes are already connected to each other.
        # Finds a component's representative.
        ru, rv = find(parent, u), find(parent, v)

        # Keep tree edges, so that every road can reach every other road.
        # This guarantees that the distance matrix will never contain inf.
        # Otherwise, it is considered a redundant edge. So, it has chance to be dropped, which can create dead end or detours.
        # Edge weights are computed using straight-line distance * a random factor between 1.0 and 1.5 to simulate a more realistic road network.
        # All edge weights are positive to ensure Dijkstra is correct.
        tree_edge = ru != rv

        if tree_edge:
            parent[ru] = rv

        if tree_edge or graph_seed.random() >= drop_prob:
            (x1, y1), (x2, y2) = graph.coords[u], graph.coords[v]
            w = math.hypot(x1 - x2, y1 - y2) * graph_seed.uniform(1.0, 1.5)
            graph.add_edge(u, v, w)

    return graph