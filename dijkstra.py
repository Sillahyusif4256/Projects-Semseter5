import heapq

def dijkstra(graph, start_vertex):
    # Initialize distances and path tracking
    distances = {vertex: float('inf') for vertex in graph}
    distances[start_vertex] = 0
    previous_vertices = {vertex: None for vertex in graph}
    
    # Priority Queue stores (distance, vertex)
    priority_queue = [(0, start_vertex)]
    
    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        # Ignore if we found a longer path to an already processed vertex
        if current_distance > distances[current_vertex]:
            continue
            
        # Explore neighbors
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight
            
            # If a shorter path is found
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_vertices[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))
                
    return distances, previous_vertices

def reconstruct_path(previous_vertices, start, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = previous_vertices[current]
    
    return path[::-1] # Reverse to get A -> L

if __name__ == "__main__":
    # --- Example Graph (Replace with your figures) ---
    graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
        'E': {'C': 10, 'D': 2, 'F': 3},
        'F': {'D': 6, 'E': 3}
        # Add your vertex 'L' and others here
    }
    
    start_node = 'A'
    target_node = 'F' # Replace with 'L' for your actual problem

    distances, prev_nodes = dijkstra(graph, start_node)
    
    # Find the lowest cost path from A to L (Target)
    if target_node in distances and distances[target_node] != float('inf'):
        final_path = reconstruct_path(prev_nodes, start_node, target_node)
        total_cost = distances[target_node]
        
        print(f"--- Dijkstra's Algorithm: Path from {start_node} to {target_node} ---")
        print("Lowest Cost Path:", " -> ".join(final_path))
        print("Total Cost of Path:", total_cost)
    else:
        print(f"Path from {start_node} to {target_node} does not exist.")

    # You would need a separate function for Prim's (Minimum Spanning Tree)  