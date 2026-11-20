from dataclasses import dataclass
import random

from graph import RoadGraph

@dataclass
class Instance:
    graph: RoadGraph
    depot: int
    pickups: list
    deliveries: list
    seed: int

    """
        Gets the the total number of pickup locations.
    """
    def get_total_pickups(self):
        return len(self.pickups)

    """
        Concats depot, pickup, and deliveries lists.
    """
    def locations(self):
        return [self.depot] + self.pickups + self.deliveries

"""
    Generates the graph and the specific number of instances and the seed.
    Calls random.Random(seed) to keep the graph and instances reproducible on their own.
    All 2n + 1 locations are sampled as distinct nodes, ensuring that no stops share the same node.
"""
def generate_instance(graph, n, seed):
    graph_seed = random.Random(seed)
    nodes = graph_seed.sample(range(graph.get_total_nodes()), 2 * n + 1)
    return Instance(graph, nodes[0], nodes[1:n + 1], nodes[n + 1:], seed)