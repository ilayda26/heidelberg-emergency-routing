import osmnx as ox

def load_graph(place="Heidelberg, Germany"):
    graph = ox.graph_from_place(place, network_type="drive")
    return graph

def get_hospital_nodes(graph, place="Heidelberg, Germany"):
    tags = {"amenity": "hospital"}
    hospitals = ox.features_from_place(place, tags)

    hospital_nodes = []

    for hospital in hospitals.geometry:
        try:
            x = hospital.centroid.x
            y = hospital.centroid.y

            node = ox.distance.nearest_nodes(graph, x, y)
            hospital_nodes.append(node)

        except Exception as e:
            print("Error:", e)

    hospital_nodes = list(set(hospital_nodes))

    return hospital_nodes