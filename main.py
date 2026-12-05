
import csv, time
from dp import dp_route
from graph import make_road_graph
from greedy import greedy_local_search_route, greedy_route
from instance import generate_instance
from preprocess import build_dist_mat
from baseline import fixed_order_route
from evaluate import route_cost, is_valid_route, optimality_gap
import argparse
from datetime import datetime, timezone
import os

# Set number of instance sizes to evaluate the algorithms on.
INSTANCES = [5,10,20,50,100,200]

# Register all algorithms for the main evaluation program.
ALGORITHMS = {
    "fixed_order": (fixed_order_route, None),
    "greedy": (greedy_route, None),
    "greedy_local_search": (greedy_local_search_route, None),
    "dp": (dp_route, 10),
}

"""
    Main function to run the trials for all of our algorithms.
    To run: python main.py --num_trials <trials> --rows_cols <num_rows_cols>
    Note that the arguments are optional.
"""
def run_tests(trials, num_rows_cols):
    if trials < 1 or trials > 20:
        print("Number of trials must between 1 and 20.")
        return

    # Row and columns need to be between 21 x 21 (441 intersections) and 100 x 100 (10000 intersections).
    if num_rows_cols < 21 or num_rows_cols > 100:
        print("Number of rows and cols must between 21 and 100.")
        return

    rows = []

    for trial in range(trials):
        # Generate a single map graph per trial
        print(f"Generating Road Graph for trial {trial}.")
        print("-" * 50)
        graph = make_road_graph(num_rows_cols, num_rows_cols, seed=trial)
        for n in INSTANCES:
            print(f"TRIAL {trial + 1}: Generating {n} requests.")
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

            print(f"Trial {trial + 1} completed for {n} requests! Writing trial results.")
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
    
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    filename = f"results_{timestamp}_{trials}_trials.csv"

    # Save the all the results into a csv file.
    with open(os.path.join("results", filename), "w", newline="") as file:
        wr = csv.DictWriter(file, fieldnames=rows[0].keys())
        wr.writeheader()
        wr.writerows(rows)

    return rows

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the trials through all algorithms. Prints a results.csv at the end.")
    parser.add_argument('--num_trials', type=int, default=10, help="Number of trials to run.")
    parser.add_argument('--rows_cols', type=int, default=50, help="Number of rows and cols in the grid.")

    args = parser.parse_args()

    run_tests(args.num_trials, args.rows_cols)