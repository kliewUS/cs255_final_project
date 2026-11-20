"""
    Helper function to compute the total route cost of the tested algorithm
"""
def route_cost(route, D):
    total_cost = 0

    for a, b in zip(route, route[1:]):
        total_cost += D[a][b]

    return total_cost

"""
    Helper function to check if the route taken by the algorithm is valid.
"""
def is_valid_route(route, n):
    # Check the route starts and ends at the depot.
    if route[0] != 0 or route[-1] != 0:
        return False

    # Do not consider the two depot visits as stops.
    stops = route[1:-1]

    # Checks if every stop aside from the depot visits are visited exactly once.
    if sorted(stops) != list(range(1, 2 * n + 1)):
        return False

        # Check if we visit delivery before pickup for any nodes, return false if this is the case.
    pos = {}
    for k, s in enumerate(stops):
        pos[s] = k

    for i in range(1, n + 1):
        if pos[i] > pos[i + n]:
            return False

    return True

"""
    Helper function to computer the optimality gap of the tested algorithm.
"""
def optimality_gap(cost, ref):
    return ((cost - ref) / ref) * 100