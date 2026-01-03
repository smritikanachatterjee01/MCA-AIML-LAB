import heapq

def best_first_search(graph, heuristics, start, goal):
    visited = set()
    priority_queue = [(heuristics[start], start)]

    while priority_queue:
        _, current = heapq.heappop(priority_queue)
        if current in visited:
            continue
        print(current, end=" ")
        visited.add(current)

        if current == goal:
            break

        for neighbor in graph[current]:
            if neighbor not in visited:
                heapq.heappush(priority_queue, (heuristics[neighbor], neighbor))

# Example graph and heuristic values
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

heuristics = {
    'A': 5,
    'B': 2,
    'C': 1,
    'D': 4,
    'E': 3,
    'F': 0
}
print("RONALD JAMES-12024006015038-MCA2A")
print("=====================================================")
print("\nBest First Search:")
best_first_search(graph, heuristics, 'A', 'F')
