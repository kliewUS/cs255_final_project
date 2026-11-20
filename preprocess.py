import heapq

"""
    Runs the Dijstkra's Algorithm with early stopping.
"""
def dijstkra(graph, source, targets=None):
    # Initalize the distances. Set all distances to infinity as no paths are known yet.
    dist = [float("inf")] * graph.get_total_nodes()
    # Initalize distance of source node to 0 and insert into priority queue.
    dist[source] = 0.0

    # Set our target locations.
    if targets:
        remaining = set(targets)
    else:
        remaining = None

    pq = [(0.0, source)]

    while pq:
        d, u = heapq.heappop(pq)

        # If popped distance is greater than recorded distance for this node, then node already has a smaller cost path.
        # Skip to the next iteration if this is the case.
        if d > dist[u]:
            continue

        # We only need distances to 2n + 1 locations, so stop dijstkra once we finalize all of the target locations.
        # This is particularly helpful for larger graphs as we only want to compute the distances to 2n + 1 target locations.
        if remaining is not None:
            remaining.discard(u)

            if not remaining:
                break

        # For every neighbor v of u, check if the path through u gives shorter distance than dist[v].
        for v, w in graph.adj[u]:
            new_dist = d + w

            # If the path through u is less than dist[v], update dist[v] and push (dist[v], v) to the priority queue.
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist, v))


    return dist

"""
    Build the distance matrix by running Dijkstra's algorithm, which contains all of the shortest distance for each target location. 
"""
def build_dist_mat(instance):
    locations = instance.locations()
    dist_mat = []
    for source in locations:
        dist = dijstkra(instance.graph, source, targets=locations)
        dist_mat.append([dist[t] for t in locations])

    return dist_mat