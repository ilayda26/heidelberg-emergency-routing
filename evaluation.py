import time
import tracemalloc
import random

from dijkstra import dijkstra
from astar import astar


def run_evaluation(graph, hospital_nodes, num_tests=5):
    nodes = list(graph.nodes)
    results = []

    while len(results) < num_tests:
        start_node = random.choice(nodes)

        tracemalloc.start()
        start_time = time.time()

        d_dist, d_hosp, d_path = dijkstra(graph, start_node, hospital_nodes)

        d_time = time.time() - start_time
        d_memory = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()

        tracemalloc.start()
        start_time = time.time()

        a_dist, a_hosp, a_path = astar(graph, start_node, hospital_nodes)

        a_time = time.time() - start_time
        a_memory = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()

        if d_dist is None or a_dist is None:
            continue

        result = {
            "test": len(results) + 1,
            "start_node": start_node,
            "dijkstra_distance": d_dist,
            "astar_distance": a_dist,
            "dijkstra_time": d_time,
            "astar_time": a_time,
            "dijkstra_memory": d_memory,
            "astar_memory": a_memory,
            "same_result": d_dist == a_dist and d_hosp == a_hosp
        }

        results.append(result)

    return results


def print_results_table(results):
    print("\nEVALUATION RESULTS")
    print("-" * 110)
    print(
        f"{'Test':<6}"
        f"{'Dijkstra Dist':<18}"
        f"{'A* Dist':<18}"
        f"{'Dijkstra Time':<18}"
        f"{'A* Time':<18}"
        f"{'Same Result':<12}"
    )
    print("-" * 110)

    for r in results:
        print(
            f"{r['test']:<6}"
            f"{r['dijkstra_distance']:<18.2f}"
            f"{r['astar_distance']:<18.2f}"
            f"{r['dijkstra_time']:<18.6f}"
            f"{r['astar_time']:<18.6f}"
            f"{str(r['same_result']):<12}"
        )

    print("-" * 110)


def print_average_results(results):
    avg_d_time = sum(r["dijkstra_time"] for r in results) / len(results)
    avg_a_time = sum(r["astar_time"] for r in results) / len(results)

    avg_d_memory = sum(r["dijkstra_memory"] for r in results) / len(results)
    avg_a_memory = sum(r["astar_memory"] for r in results) / len(results)

    avg_d_distance = sum(r["dijkstra_distance"] for r in results) / len(results)
    avg_a_distance = sum(r["astar_distance"] for r in results) / len(results)

    print("\nAVERAGE RESULTS")
    print("-" * 40)
    print(f"Average Dijkstra distance: {avg_d_distance:.2f}")
    print(f"Average A* distance: {avg_a_distance:.2f}")
    print(f"Average Dijkstra time: {avg_d_time:.6f} seconds")
    print(f"Average A* time: {avg_a_time:.6f} seconds")
    print(f"Average Dijkstra memory: {avg_d_memory:.2f} bytes")
    print(f"Average A* memory: {avg_a_memory:.2f} bytes")
    print("-" * 40)