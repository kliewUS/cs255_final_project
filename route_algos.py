
"""
    The baseline algorithm that will be compared with every other algorithm.
    dist_mat is not used here, but will be used in the main script to compute
    the total route cost of the algorithm.
    The baseline algorithm simply processes pickup and delivery locations
    in input order.
"""

from greedy import greedy_local_search_route, greedy_route
from dp import dp_route


def fixed_order_route(dist_mat, n):
    route = [0]
    for i in range(1, n + 1):
        route += [i, i + n]
    route.append(0)
    return route


# Register all algorithms for the main evaluation program.
ALGORITHMS = {
    "fixed_order": (fixed_order_route, None),
    "greedy": (greedy_route, None),
    "greedy_local_search": (greedy_local_search_route, None),
    "dp": (dp_route, 10),
}
