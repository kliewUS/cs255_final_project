
"""Tests for the CS 255 exact pickup/delivery DP route solver.

Run with: python test_dp.py
"""
import itertools
import random
from dp import dp_route
from evaluate import route_cost, is_valid_route
from graph import make_road_graph
from instance import generate_instance
from preprocess import build_dist_mat


def brute_force_cost(dist_mat, n):
    """Small-instance independent oracle: try all valid stop orders."""
    best = float("inf")
    for stops in itertools.permutations(range(1, 2 * n + 1)):
        position = {stop: idx for idx, stop in enumerate(stops)}
        if all(position[i] < position[i + n] for i in range(1, n + 1)):
            best = min(best, route_cost([0, *stops, 0], dist_mat))
    return best


def test_small_optimality():
    rng = random.Random(255)
    for n in (1, 2, 3, 4):
        for trial in range(8):
            size = 2 * n + 1
            dist_mat = [[0.0] * size for _ in range(size)]
            for i in range(size):
                for j in range(i + 1, size):
                    dist_mat[i][j] = dist_mat[j][i] = rng.randint(1, 50)

            route = dp_route(dist_mat, n)
            assert is_valid_route(route, n), (n, trial, route)
            assert route_cost(route, dist_mat) == brute_force_cost(dist_mat, n)


def test_graph_integration():
    graph = make_road_graph(10, 10, seed=2)
    instance = generate_instance(graph, 5, seed=1005)
    dist_mat = build_dist_mat(instance)
    route = dp_route(dist_mat, 5)
    assert is_valid_route(route, 5)
    assert route_cost(route, dist_mat) <= route_cost(
        [0, 1, 6, 2, 7, 3, 8, 4, 9, 5, 10, 0], dist_mat
    )


def test_edge_cases():
    assert dp_route([[0.0]], 0) == [0, 0]
    assert dp_route([[0, 2, 3], [2, 0, 4], [3, 4, 0]], 1) == [0, 1, 2, 0]
    for bad_matrix in ([[0]], [[0, 1], [1, 0]]):
        try:
            dp_route(bad_matrix, 1)
        except ValueError:
            pass
        else:
            raise AssertionError("Expected shape validation")


if __name__ == "__main__":
    test_small_optimality()
    print("PASS: 32 brute-force comparisons")
    test_graph_integration()
    print("PASS: graph/preprocessing integration")
    test_edge_cases()
    print("PASS: edge cases")
