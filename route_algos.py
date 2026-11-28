"""
    The baseline algorithm that will be compared with every other algorithm.
    dist_mat is not used here, but will used in the main script to compute the total route cost of the algorithm.
    The baseline algorithm simply processes the pickup and delivery locations in input order.
    ie: "P1 -> D1 -> P1 -> D2 -> ... -> Pn -> Dn"
"""
from greedy import greedy_local_search_route, greedy_route


def fixed_order_route(dist_mat, n):
    route = [0]
    for i in range(1, n + 1):
        route += [i, i + n]
    route.append(0)
    return route

# Constant variable to hold the algorithms, so that it can be easily processed by the main script.
ALGORITHMS = {
    "fixed_order": (fixed_order_route, None),
    "greedy": (greedy_route, None),
    "greedy_local_search": (greedy_local_search_route, None),
    # "dp": (dp_route, 10)
}
