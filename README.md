# Delivery Route Planner - CS 255 Final Project

## Division of Labor
- Arshadeep Kamal - Dynamic Programming implementation, state transitions, complexity analysis, and correctness tests.
- Sathaya Kumaraguru - Greedy algorithm implementation and pair-location local search, and correctness tests.
- Khai Yuan Liew - Preprocessing (Undirected Weighted Graph, Dijkstra + distance matrix, instance generator), evaluation setup, fixed-order baseline, and plotting code. 

## Installing the required dependences
Python 3.12.16 was used for this project. It's highly recommended to install the dependences in a virtual environment such as `venv` or `conda`. To install the required dependences, run `pip install -r requirements.txt`. You can look at the required dependencies along with their versions in the `requirements.txt` file.

## Setup Instructions
To install the dependencies, run the following: `pip install -r requirements.txt`

## Evaluation Instructions
To evaluate the algorithms, run the main function: `python main.py`. By default, it will generate a 50 x 50 grid and run through 10 trials for the fixed-order baseline, greedy algorithm, and dynamic programming algorithm (5 and 10 requests only), testing against from 5 requests to 200 requests. A results csv file is outputted, recording down the average total distance cost, execution time, and optimality gap and reference over 10 trials. 

Optionally, you can change the number of trials (1 to 20) (`--num_trials`) and the number of rows_cols (21 to 100) (`--rows_cols`)

From there, you can run the plot_graphs_table.py with the results csv file as the argument to obtain the average +/- standard deviation of the cost, run_time, and optimality gap.

`python plot_graphs_tables.py --csv_file_path <results_csv_file>`

## Sample Plots and Table (10 Trials)

### Average cost over number of requests
![cost_over_instances](/results/results_112926/avg_cost_vs_n.png)

### Average run-time over number of requests
![cost_over_instances](/results/results_112926/avg_runtime_vs_n.png)

### Average optimality gap over number of requests
![cost_over_instances](/results/results_112926/avg_gap_vs_n.png)

### Average preprocessing time (Mean +/- std)
| Requests | Runs (2n + 1) | Mean Time (s) | Std Time (s) | Time/run (s) |
|----------|---------------|-------------|------------|------------|
| 5        | 11            | 0.0105        | 0.0005       | 0.00095      |
| 10       | 21            | 0.0176        | 0.0007       | 0.00084      |
| 20       | 41            | 0.0347        | 0.0006       | 0.00085      |
| 50       | 101           | 0.0864        | 0.0013       | 0.00086      |
| 100      | 201           | 0.1767        | 0.0033       | 0.00088      |
| 200      | 401           | 0.3525        | 0.0063       | 0.00088      |

### Average metrics by algorithm over number of requests (Mean +/- std)
| Algorithm           | Requests | Mean Cost | Std Cost | Mean Run Time | Std Run Time | Mean Gap | Std Gap |
|---------------------|----------|-----------|----------|---------------|--------------|----------|--------------|
| dp                  | 5        | 246.60    | 34.88    | 4.77e-4       | 3.11e-5      | 0.0      | 0.0          |
| dp                  | 10       | 356.57    | 27.15    | 5.04e-1       | 1.24e-2      | 0.0      | 0.0          |
| fixed_order         | 5        | 422.91    | 54.17    | 3.38e-6       | 6.66e-7      | 72.88    | 20.87        |
| fixed_order         | 10       | 817.67    | 88.40    | 1.00e-6       | 1.07e-7      | 130.60   | 31.57        |
| fixed_order         | 20       | 1551.34   | 175.41   | 1.93e-6       | 4.17e-7      | 211.40   | 32.25        |
| fixed_order         | 50       | 3826.69   | 191.24   | 3.51e-6       | 2.09e-6      | 373.80   | 35.54        |
| fixed_order         | 100      | 7669.49   | 300.28   | 4.97e-6       | 1.00e-6      | 560.41   | 33.99        |
| fixed_order         | 200      | 15402.90  | 442.60   | 8.74e-6       | 8.47e-7      | 814.83   | 27.36        |
| greedy              | 5        | 277.21    | 41.14    | 8.18e-6       | 1.07e-6      | 12.87    | 10.78        |
| greedy              | 10       | 427.53    | 33.27    | 1.22e-5       | 7.05e-7      | 20.26    | 10.30        |
| greedy              | 20       | 586.63    | 67.95    | 3.76e-5       | 1.81e-6      | 17.58    | 10.15        |
| greedy              | 50       | 937.60    | 46.46    | 1.76e-4       | 1.14e-5      | 15.89    | 4.60         |
| greedy              | 100      | 1343.34   | 52.15    | 6.53e-4       | 2.21e-5      | 15.60    | 4.06         |
| greedy              | 200      | 1979.26   | 58.71    | 2.52e-3       | 1.55e-4      | 17.55    | 3.36         |
| greedy_local_search | 5        | 248.21    | 33.89    | 3.29e-5       | 7.19e-6      | 0.73     | 2.32         |
| greedy_local_search | 10       | 376.13    | 31.16    | 1.98e-4       | 5.44e-5      | 5.51     | 4.31         |
| greedy_local_search | 20       | 499.85    | 48.36    | 1.37e-3       | 2.77e-4      | 0.0      | 0.0          |
| greedy_local_search | 50       | 809.81    | 42.97    | 1.84e-2       | 5.20e-3      | 0.0      | 0.0          |
| greedy_local_search | 100      | 1162.60   | 42.18    | 1.51e-1       | 2.66e-2      | 0.0      | 0.0          |
| greedy_local_search | 200      | 1684.38   | 48.59    | 1.47e+0       | 1.81e-1      | 0.0      | 0.0          |