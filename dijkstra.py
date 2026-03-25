import heapq

def dijkstra(graph, start, hospital_nodes):
    queue = [(0, start)]
    visited = set()
    distances = {start: 0}
    previous = {}

    while queue:
        current_distance, current_node = heapq.heappop(queue)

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

            return current_distance, current_node, path

        for neighbor in graph.neighbors(current_node):
            edge_data = graph.get_edge_data(current_node, neighbor)
            weight = edge_data[0]["length"]

            new_distance = current_distance + weight

            if neighbor not in distances or new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (new_distance, neighbor))

    return None, None, []