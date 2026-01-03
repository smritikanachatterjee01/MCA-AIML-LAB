def ida_star(start, goal, graph, heuristic):
    def search(path, g, bound):
        node = path[-1]
        f = g + heuristic[node]
        if f > bound:
            return f
        if node == goal:
            return "FOUND"
        min_bound = float("inf")
        for neighbor, cost in graph[node]:
            if neighbor not in path:  # avoid cycles
                path.append(neighbor)
                t = search(path, g + cost, bound)
                if t == "FOUND":
                    return "FOUND"
                if t < min_bound:
                    min_bound = t
                path.pop()
        return min_bound

    bound = heuristic[start]
    path = [start]
    while True:
        t = search(path, 0, bound)
        if t == "FOUND":
            return path
        if t == float("inf"):
            return None
        bound = t

# Example Graph
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 1), ('E', 5)],
    'C': [('F', 2)],
    'D': [('G', 2)],
    'E': [('G', 1)],
    'F': [('G', 5)],
    'G': []
}
heuristic = {'A': 7, 'B': 6, 'C': 5, 'D': 4, 'E': 2, 'F': 3, 'G': 0}
print("="*50)
print("SMRITIKANA CHATTERJEE-12024006015046-MCA2A")
print("="*50)

print("IDA* Path:", ida_star('A', 'G', graph, heuristic))
