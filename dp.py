
"""Exact pickup-and-delivery route planning using dynamic programming.

The distance matrix indices follow the project convention:
    0                 depot
    1 .. n            pickup locations
    n + 1 .. 2*n      matching delivery locations

Each request has one of three statuses: unpicked (0), picked up (1),
or delivered (2). A DP state is (status_code, current_location).
"""

from functools import lru_cache
from math import inf, isfinite


def dp_route(dist_mat, n):
    """Return a minimum-distance valid route, starting/ending at the depot.

    This is exact and exponential-time, intended for small instances (n <= 10).
    Returns a list such as [0, 1, 3, 2, 4, 0] for n=2.
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    size = 2 * n + 1
    if len(dist_mat) != size or any(len(row) != size for row in dist_mat):
        raise ValueError(f"distance matrix must be {size} by {size}")
    if any(not isfinite(value) or value < 0 for row in dist_mat for value in row):
        raise ValueError("distance matrix must contain finite nonnegative costs")
    if n == 0:
        return [0, 0]

    # Status of request i is the base-3 digit at position i.
    powers = [3 ** i for i in range(n)]
    completed = 3 ** n - 1
    next_stop = {}

    @lru_cache(maxsize=None)
    def remaining_cost(status, current):
        """Minimum extra cost from this state through return to depot."""
        if status == completed:
            return dist_mat[current][0]

        best_cost = inf
        best_stop = None
        best_status = None

        for i, power in enumerate(powers):
            digit = (status // power) % 3
            if digit == 2:
                continue

            if digit == 0:
                stop = i + 1           # Pick up request i.
            else:
                stop = i + n + 1       # Deliver request i.

            next_status = status + power
            candidate = dist_mat[current][stop] + remaining_cost(
                next_status, stop
            )

            if candidate < best_cost:
                best_cost = candidate
                best_stop = stop
                best_status = next_status

        next_stop[(status, current)] = (best_status, best_stop)
        return best_cost

    remaining_cost(0, 0)

    # Reconstruct the optimal route from decisions stored by DP.
    route = [0]
    status, current = 0, 0
    while status != completed:
        status, current = next_stop[(status, current)]
        route.append(current)
    route.append(0)
    return route
