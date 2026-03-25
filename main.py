import random
from graph import load_graph, get_hospital_nodes
from dijkstra import dijkstra
from astar import astar
from evaluation import run_evaluation, print_results_table, print_average_results
from validation import validate_path

graph = load_graph()
hospital_nodes = get_hospital_nodes(graph)

print("Graph and hospitals loaded!")

# Single test
start_node = random.choice(list(graph.nodes))

print("\nStart node:", start_node)

d_distance, d_hospital, d_path = dijkstra(graph, start_node, hospital_nodes)

print("DIJKSTRA RESULTS")
print("Shortest distance:", d_distance)
print("Nearest hospital:", d_hospital)
print("Path length:", len(d_path))

validate_path(graph, start_node, d_hospital, d_distance)

a_distance, a_hospital, a_path = astar(graph, start_node, hospital_nodes)


print("\nA* RESULTS")
print("Shortest distance:", a_distance)
print("Nearest hospital:", a_hospital)
print("Path length:", len(a_path))

# Evaluation
print("\nRunning evaluation...")

results = run_evaluation(graph, hospital_nodes, num_tests=5)
print_results_table(results)
print_average_results(results)

# VISUALIZATION (OPTIONAL)
import osmnx as ox
ox.plot_graph_route(graph, d_path)