"""
    Test cases for baseline algorithm
    To run these cases: python test_dp.py
"""
from baseline import fixed_order_route
from evaluate import route_cost, is_valid_route
from graph import make_road_graph
from instance import generate_instance
from preprocess import build_dist_mat

def test_valid_route():
    positions = [0, 3, 1, 2, 4]
    distances = [[abs(a - b) for b in positions] for a in positions]
    baseline = fixed_order_route(distances, 2)
    assert baseline, [0, 1, 3, 2, 4, 0]
    assert route_cost(baseline, distances), 12
    assert is_valid_route(baseline, 2)

def test_reversed_pickup_delivery_location():
    reversed_baseline = [0, 3, 1, 2, 4, 0]
    assert not is_valid_route(reversed_baseline, 2)

def test_duplicate_pickup_location():
    dup_baseline = [0, 1, 3, 1, 2, 4, 0]
    assert not is_valid_route(dup_baseline, 2)

def test_duplicate_delivery_location():
    dup_baseline = [0, 1, 3, 3, 2, 4, 0]
    assert not is_valid_route(dup_baseline, 2)

def test_no_starting_depot():
    no_starting_depot = [1, 3, 2, 4, 0]
    assert not is_valid_route(no_starting_depot, 2)

def test_no_returning_depot():
    no_returning_depot = [0, 1, 3, 2, 4]
    assert not is_valid_route(no_returning_depot, 2)

def test_baseline_graph_integration():
    graph = make_road_graph(10, 10, seed=7)
    instance = generate_instance(graph, 5, seed=1015)
    dist_mat = build_dist_mat(instance)
    baseline_route = fixed_order_route(dist_mat, 5)

    assert is_valid_route(baseline_route, 5)
    assert route_cost(baseline_route, dist_mat) == route_cost(
        [0, 1, 6, 2, 7, 3, 8, 4, 9, 5, 10, 0], dist_mat
    )

def test_graph():
    graph = make_road_graph(21, 21, seed=7)
    instance = generate_instance(graph, 50, seed=1015)
    dist_mat = build_dist_mat(instance)
    baseline_route = fixed_order_route(dist_mat, 50)
    assert is_valid_route(baseline_route, 50)
    assert route_cost(baseline_route, dist_mat) == route_cost(
        [0, 1, 51, 2, 52, 3, 53, 4, 54, 5, 55, 6, 56, 7, 57, 8, 58, 9, 59, 10, 60, 
         11, 61, 12, 62, 13, 63, 14, 64, 15, 65, 16, 66, 17, 67, 18, 68, 19, 69, 20, 70, 
         21, 71, 22, 72, 23, 73, 24, 74, 25, 75, 26, 76, 27, 77, 28, 78, 29, 79, 30, 80, 
         31, 81, 32, 82, 33, 83, 34, 84, 35, 85, 36, 86, 37, 87, 38, 88, 39, 89, 40, 90, 
         41, 91, 42, 92, 43, 93, 44, 94, 45, 95, 46, 96, 47, 97, 48, 98, 49, 99, 50, 100, 0], dist_mat
    )
 

def test_large_instances():
    graph = make_road_graph(50, 50, seed=9)
    instance = generate_instance(graph, 200, seed=1025)
    dist_mat = build_dist_mat(instance)
    baseline_route = fixed_order_route(dist_mat, 200)

    assert is_valid_route(baseline_route, 200)
    assert route_cost(baseline_route, dist_mat) == route_cost(
        [0, 1, 201, 2, 202, 3, 203, 4, 204, 5, 205, 6, 206, 7, 207, 8, 208, 9, 209, 10, 210, 
         11, 211, 12, 212, 13, 213, 14, 214, 15, 215, 16, 216, 17, 217, 18, 218, 19, 219, 20, 220, 
         21, 221, 22, 222, 23, 223, 24, 224, 25, 225, 26, 226, 27, 227, 28, 228, 29, 229, 30, 230, 
         31, 231, 32, 232, 33, 233, 34, 234, 35, 235, 36, 236, 37, 237, 38, 238, 39, 239, 40, 240, 
         41, 241, 42, 242, 43, 243, 44, 244, 45, 245, 46, 246, 47, 247, 48, 248, 49, 249, 50, 250, 
         51, 251, 52, 252, 53, 253, 54, 254, 55, 255, 56, 256, 57, 257, 58, 258, 59, 259, 60, 260, 
         61, 261, 62, 262, 63, 263, 64, 264, 65, 265, 66, 266, 67, 267, 68, 268, 69, 269, 70, 270, 
         71, 271, 72, 272, 73, 273, 74, 274, 75, 275, 76, 276, 77, 277, 78, 278, 79, 279, 80, 280, 
         81, 281, 82, 282, 83, 283, 84, 284, 85, 285, 86, 286, 87, 287, 88, 288, 89, 289, 90, 290, 
         91, 291, 92, 292, 93, 293, 94, 294, 95, 295, 96, 296, 97, 297, 98, 298, 99, 299, 100, 300, 
         101, 301, 102, 302, 103, 303, 104, 304, 105, 305, 106, 306, 107, 307, 108, 308, 109, 309, 110, 310, 
         111, 311, 112, 312, 113, 313, 114, 314, 115, 315, 116, 316, 117, 317, 118, 318, 119, 319, 120, 320, 
         121, 321, 122, 322, 123, 323, 124, 324, 125, 325, 126, 326, 127, 327, 128, 328, 129, 329, 130, 330, 
         131, 331, 132, 332, 133, 333, 134, 334, 135, 335, 136, 336, 137, 337, 138, 338, 139, 339, 140, 340, 
         141, 341, 142, 342, 143, 343, 144, 344, 145, 345, 146, 346, 147, 347, 148, 348, 149, 349, 150, 350, 
         151, 351, 152, 352, 153, 353, 154, 354, 155, 355, 156, 356, 157, 357, 158, 358, 159, 359, 160, 360, 
         161, 361, 162, 362, 163, 363, 164, 364, 165, 365, 166, 366, 167, 367, 168, 368, 169, 369, 170, 370, 
         171, 371, 172, 372, 173, 373, 174, 374, 175, 375, 176, 376, 177, 377, 178, 378, 179, 379, 180, 380, 
         181, 381, 182, 382, 183, 383, 184, 384, 185, 385, 186, 386, 187, 387, 188, 388, 189, 389, 190, 390, 
         191, 391, 192, 392, 193, 393, 194, 394, 195, 395, 196, 396, 197, 397, 198, 398, 199, 399, 200, 400, 0], dist_mat
    )     


if __name__ == "__main__":
    test_valid_route()
    test_reversed_pickup_delivery_location()
    test_duplicate_pickup_location()
    test_duplicate_delivery_location()
    test_no_starting_depot()
    test_no_returning_depot()
    print("Route Validation Tests Passed!")
    test_graph()
    test_large_instances()
    print("Graph and Instance Tests Passed!")
    print("All tests passed!")