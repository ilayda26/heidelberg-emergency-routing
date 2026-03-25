import heapq
import math

def heuristic(graph, node, hospital_nodes):
    node_x = graph.nodes[node]["x"]
    node_y = graph.nodes[node]["y"]

    min_distance = float("inf")

    for hospital in hospital_nodes:
        hospital_x = graph.nodes[hospital]["x"]
        hospital_y = graph.nodes[hospital]["y"]

        distance = math.sqrt((node_x - hospital_x) ** 2 + (node_y - hospital_y) ** 2)

        if distance < min_distance:
            min_distance = distance

    return min_distance


def astar(graph, start, hospital_nodes):
    queue = [(0, start)]
    visited = set()
    g_score = {start: 0}
    previous = {}

    while queue:
        current_f, current_node = heapq.heappop(queue)

        if current_node in visited:
            continue

        visited.add(current_node)

        if current_node in hospital_nodes:
            path = []
            node = current_node

            while node != start:
                path.append(node)
                node = previous[node]

            path.append(start)
            path.reverse()

            return g_score[current_node], current_node, path

        for neighbor in graph.neighbors(current_node):
            edge_data = graph.get_edge_data(current_node, neighbor)
            weight = edge_data[0]["length"]

            new_g = g_score[current_node] + weight

            if neighbor not in g_score or new_g < g_score[neighbor]:
                g_score[neighbor] = new_g
                previous[neighbor] = current_node

                h = heuristic(graph, neighbor, hospital_nodes)
                f = new_g + h

                heapq.heappush(queue, (f, neighbor))

    return None, None, []