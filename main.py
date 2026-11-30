
import csv, time
from graph import make_road_graph
from instance import generate_instance
from preprocess import build_dist_mat
from route_algos import ALGORITHMS
from evaluate import route_cost, is_valid_route, optimality_gap

INSTANCES = [5,10,20,50,100,200]
TRIALS = 10
ROWS, COLS = 50, 50 # By default, we have 2500 nodes 

"""
    Main function to run the trials for all of our algorithms.
"""
def run_tests():
    rows = []

    for trial in range(TRIALS):
        # Generate a single map graph per trial
        print(f"Generating Road Graph for trial {trial}.")
        print("-" * 50)
        graph = make_road_graph(ROWS, COLS, seed=trial)
        for n in INSTANCES:
            print(f"TRIAL {trial + 1}: Generating {n} instances.")
            print("-" * 50)
            inst = generate_instance(graph, n, seed=1000*n + trial)

            # Record the preprocessing time.
            timer = time.perf_counter()
            dist_mat = build_dist_mat(inst)
            prepration_time = time.perf_counter() - timer

            results = {}
            for name, (algo, max_n) in ALGORITHMS.items():

                if max_n is not None and n > max_n:
                    continue

                print(f"Running Trial {trial + 1} for {name} algorithm.")
                print("-" * 50)
                
                # Record the algorithm running time.
                timer = time.perf_counter()
                route = algo(dist_mat, n)
                run_time = time.perf_counter() - timer

                # Raise an error if we have found an invalid route.
                if not is_valid_route(route, n):
                    raise ValueError(f"{name} invalid route at trial {trial + 1} and {n} instances.")

                # Record the total route cost and run_time of the algorithm.
                results[name] = (route_cost(route, dist_mat), run_time)

            # Use the exact optimum as the gap reference for DP. Otherwise, use the best known solution as the gap reference.
            if "dp" in results:
                reference, reference_type = results["dp"][0], "optimal"
            else:
                reference, reference_type = min(c for c, _ in results.values()), "best_known"

            print(f"Trial {trial + 1} for {name} algorithm completed! Writing trial results.")
            print("-" * 50)
            # Write each trial as a separate row.
            for name, (cost, run_time) in results.items():
                rows.append({"trial": trial, 
                             "n": n, 
                             "algorithm": name,
                             "cost": cost,
                             "run_time": run_time,
                             "prepration_time": prepration_time,
                             "optimality_gap": optimality_gap(cost, reference),
                             "gap_reference": reference_type
                             })

    print("Trial evaluation completed! Writing all of the results to the csv file.")
    # Save the all the results into a csv file.
    with open("results.csv", "w", newline="") as file:
        wr = csv.DictWriter(file, fieldnames=rows[0].keys())
        wr.writeheader()
        wr.writerows(rows)

    return rows

if __name__ == "__main__":
    run_tests()