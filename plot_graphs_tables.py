import argparse
import pandas as pd
import matplotlib.pyplot as plt
import os

"""
    Saves the avg results in a csv file along with the graphs for cost, run time and optimality gap over the number of instances.
"""
def save_avg_results(csv_file_path):

    df = pd.read_csv(csv_file_path)

    output_dir = os.path.join("results", os.path.splitext(os.path.basename(csv_file_path))[0])
    os.makedirs(output_dir, exist_ok=True)

    metrics = ["cost", "run_time", "optimality_gap", "prepration_time"]
    # Group by algorithm and number of instances and aggregates by mean, std, and total trial count.
    avg_df = df.groupby(["algorithm", "n"], as_index=False)[metrics].agg(["mean", "std", "count"])
    print(avg_df)
    avg_df.to_csv(os.path.join(output_dir, "avg_metrics_by_algorithm_n.csv"), index=False)

    # Plot setup
    algo_order = ["fixed_order", "dp", "greedy", "greedy_local_search"]
    markers = {"fixed_order": "o", "dp": "D", "greedy": "s", "greedy_local_search": "^"}
    ylabels = ["Average total distance cost", "Average run time (s)", "Average optimality gap (%)"]

    filenames = ["avg_cost_vs_n.png", "avg_runtime_vs_n.png", "avg_gap_vs_n.png"]

    for idx, metric in enumerate(metrics):
        if idx > 2:
            break

        fig, ax = plt.subplots(figsize=(7,5))

        # Setup line plots for each algorithm.
        for algo in algo_order:
            points = avg_df[avg_df["algorithm"] == algo]
            if points.empty:
                continue
            # Set error bars (mean +/- std)
            ax.errorbar(points["n"], points[f'{metric}']["mean"], yerr=points[f"{metric}"]["std"], marker=markers[algo], capsize=3, label=algo)
        ax.set_xlabel("Number of requests (n)")
        ax.set_ylabel(ylabels[idx])

        # Set xscale to log and yscale to log (run_time only) to make plots more readable.
        if metric == "run_time":
            ax.set_yscale("log")
        else:
            ax.set_yscale("linear")

        ax.set_xscale("log")
        ax.set_xticks(sorted(df["n"].unique()))
        ax.set_xticklabels(sorted(df["n"].unique()))
        ax.grid(True, alpha=0.5)
        ax.legend()
        ax.set_title(f"Avg. {metric} over n (mean +/- std over {avg_df["cost"]["count"][0]} trials)")
        fig.tight_layout()
        # Save the plot.
        fig.savefig(os.path.join(output_dir, filenames[idx]), dpi=150)
        plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Creates the graphs and tables for the report.")
    parser.add_argument('--csv_file_path', default='results/results_112926.csv')
    args = parser.parse_args()
    save_avg_results(args.csv_file_path)