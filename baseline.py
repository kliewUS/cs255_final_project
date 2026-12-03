
"""
    The baseline algorithm that will be compared with every other algorithm.
    dist_mat is not used here, but will be used in the main script to compute
    the total route cost of the algorithm.
    The baseline algorithm simply processes pickup and delivery locations
    in input order.
"""
def fixed_order_route(dist_mat, n):
    route = [0]
    for i in range(1, n + 1):
        route += [i, i + n]
    route.append(0)
    return route