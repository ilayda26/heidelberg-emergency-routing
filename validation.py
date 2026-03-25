import networkx as nx

def validate_path(graph, start, hospital_node, dijkstra_distance):
    try:
        path = nx.shortest_path(graph, start, hospital_node, weight="length")

        total_distance = 0

        for i in range(len(path) - 1):
            edge_data = graph.get_edge_data(path[i], path[i+1])
            total_distance += edge_data[0]["length"]

        print("\nVALIDATION")
        print("Dijkstra distance:", dijkstra_distance)
        print("NetworkX distance:", total_distance)

        if abs(dijkstra_distance - total_distance) < 1e-3:
            print("Result is CORRECT ✅")
        else:
            print("Result is NOT correct ❌")

    except Exception as e:
        print("Validation error:", e)