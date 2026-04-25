import json

def load_graph(filename):
    with open(filename, 'r') as file:
        return json.load(file)

def get_neighbors(graph, city):
    if city not in graph:
        print(f"Error: '{city}' not found in the graph.")
        print(f"Available cities: {list(graph.keys())}")
        return

    neighbors = graph[city]

    if not neighbors:
        print(f"{city} has no neighbors.")
        return

    print(f"\nNeighbors of {city}:")
    print("-" * 40)
    print(f"  {'City':<25} {'Distance (km)'}")
    print("-" * 40)

    for neighbor, distance in sorted(neighbors.items(), key=lambda x: x[1]):
        print(f"  {neighbor:<25} {distance} km")

    print("-" * 40)
    print(f"  Total neighbors: {len(neighbors)}")

if __name__ == "__main__":
    filename = 'romania.json'
    romania_graph = load_graph(filename)

    print("Graph loaded successfully!")
    print(f"Number of cities (nodes): {len(romania_graph)}")
    print(f"Available cities: {', '.join(romania_graph.keys())}\n")
    
    city_input = input("Enter a city name to find its neighbors (e.g., Arad, Sibiu): ").strip().capitalize()
    
    get_neighbors(romania_graph, city_input)
    
    print("\n" + "=" * 50)
    print("COMPLETE CITY INFORMATION (ALL CITIES)")
    print("=" * 50)
    
    for city in romania_graph.keys():
        get_neighbors(romania_graph, city)
