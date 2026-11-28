from evaluate import route_cost


def greedy_route(dist_mat, n):
    """Choose the closest eligible stop, breaking distance ties by stop ID."""
    route = [0]
    eligible = set(range(1, n + 1))
    while eligible:
        distances = dist_mat[route[-1]]
        stop = min(eligible, key=lambda candidate: (distances[candidate], candidate))
        route.append(stop)
        eligible.remove(stop)
        if stop <= n:
            eligible.add(stop + n)
    route.append(0)
    return route


def _relocate_pair(route, pickup, delivery, dist_mat):
    """Find the cheapest reinsertion of one request into the rest of the route."""
    remaining = [stop for stop in route if stop != pickup and stop != delivery]
    best_extra = float("inf")
    cheapest_pickup_extra = float("inf")
    cheapest_pickup_gap = 1
    pickup_gap = delivery_gap = 1

    # Each gap is an edge between consecutive stops, including the depot edges.
    for gap, (left, right) in enumerate(zip(remaining, remaining[1:]), start=1):
        old_edge = dist_mat[left][right]
        together_extra = (
            dist_mat[left][pickup] + dist_mat[pickup][delivery] + dist_mat[delivery][right] - old_edge
        )
        if together_extra < best_extra:
            best_extra = together_extra
            pickup_gap = delivery_gap = gap

        # In different gaps the costs add. Only the cheapest earlier pickup
        # matters for a delivery here, so one scan covers every legal placement.
        delivery_extra = dist_mat[left][delivery] + dist_mat[delivery][right] - old_edge
        separate_extra = cheapest_pickup_extra + delivery_extra
        if separate_extra < best_extra:
            best_extra = separate_extra
            pickup_gap, delivery_gap = cheapest_pickup_gap, gap

        pickup_extra = dist_mat[left][pickup] + dist_mat[pickup][right] - old_edge
        if pickup_extra < cheapest_pickup_extra:
            cheapest_pickup_extra, cheapest_pickup_gap = pickup_extra, gap

    # Insert the later stop first so both indices refer to the original gaps.
    remaining.insert(delivery_gap, delivery)
    remaining.insert(pickup_gap, pickup)
    return remaining


def greedy_local_search_route(dist_mat, n, max_passes=1000):
    """Start with greedy and accept the best improving pair relocation per pass.

    Stop when a pass finds no improvement or after max_passes (1,000 by default).
    A limit of zero returns the initial greedy route.
    """
    route = greedy_route(dist_mat, n)
    cost = route_cost(route, dist_mat)
    for _ in range(max_passes):
        best_route, best_cost = route, cost
        for pickup in range(1, n + 1):
            candidate = _relocate_pair(route, pickup, pickup + n, dist_mat)
            candidate_cost = route_cost(candidate, dist_mat)
            if candidate_cost < best_cost:
                best_route, best_cost = candidate, candidate_cost
        if best_cost == cost:
            break
        route, cost = best_route, best_cost
    return route
