"""Sanity checks for greedy.py. Run with `python -m unittest`.

The last test compares a single request's best relocation with brute force on three orders.
"""

import unittest
from itertools import permutations
from random import Random

from evaluate import is_valid_route, route_cost
from greedy import _relocate_pair, greedy_local_search_route, greedy_route


class GreedyRouteTests(unittest.TestCase):
    def test_street_example(self):
        # Depot, pickup A, pickup B, delivery A, delivery B.
        positions = [0, 2, -1, 1, 4]
        distances = [[abs(a - b) for b in positions] for a in positions]
        greedy = greedy_route(distances, 2)
        improved = greedy_local_search_route(distances, 2)
        self.assertEqual(greedy, [0, 2, 1, 3, 4, 0])
        self.assertEqual(route_cost(greedy, distances), 12)
        self.assertTrue(is_valid_route(improved, 2))
        self.assertEqual(route_cost(improved, distances), 10)
        self.assertEqual(greedy_local_search_route(distances, 2, max_passes=0), greedy)

    def test_empty_single_and_tied_requests(self):
        for n, expected in [(0, [0, 0]), (1, [0, 1, 2, 0]), (2, [0, 1, 2, 3, 4, 0])]:
            with self.subTest(n=n):
                size = 2 * n + 1
                distances = [[int(a != b) for b in range(size)] for a in range(size)]
                self.assertEqual(greedy_route(distances, n), expected)
                self.assertEqual(greedy_local_search_route(distances, n), expected)

    def test_pair_relocation_matches_exhaustive_search(self):
        # With three requests we can enumerate every route and score it from scratch.
        n = 3
        size = 2 * n + 1
        valid = []
        for stops in permutations(range(1, size)):
            route = [0, *stops, 0]
            if is_valid_route(route, n):
                valid.append(route)
        rng = Random(255)
        for _ in range(10):
            distances = [[rng.randint(1, 40) for _ in range(size)] for _ in range(size)]
            start = rng.choice(valid)
            for pickup in range(1, n + 1):
                pair = {pickup, pickup + n}
                rest = [stop for stop in start if stop not in pair]
                neighbors = [route for route in valid
                             if [stop for stop in route if stop not in pair] == rest]
                candidate = _relocate_pair(start, pickup, pickup + n, distances)
                self.assertIn(candidate, neighbors)
                best_cost = min(route_cost(route, distances) for route in neighbors)
                self.assertEqual(route_cost(candidate, distances), best_cost)


if __name__ == "__main__":
    unittest.main()
