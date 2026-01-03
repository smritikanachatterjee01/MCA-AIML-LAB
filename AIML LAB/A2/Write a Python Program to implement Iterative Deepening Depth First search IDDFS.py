def dls(graph, node, target, depth):
    if depth == 0:
        return node == target
    if depth > 0:
        for neighbor in graph.get(node, []):
            if dls(graph, neighbor, target, depth - 1):
                return True
    return False

def iddfs(graph, start, target, max_depth):
    for depth in range(max_depth + 1):
        if dls(graph, start, target, depth):
            return True
    return False

# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

target_node = 'F'
max_depth = 3
print("RONALD JAMES-12024006015038-MCA2A")
print("=====================================================")
print("\nIDDFS search:")
found = iddfs(graph, 'A', target_node, max_depth)
print(f"Target {target_node} found: {found}")
