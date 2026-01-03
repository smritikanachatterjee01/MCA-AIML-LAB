import heapq

class Node:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g  # cost from start to current
        self.h = h  # heuristic estimate to goal
        self.f = g + h

    def __lt__(self, other):
        return self.f < other.f

def a_star(start, goal, graph, heuristic):
    open_list = []
    heapq.heappush(open_list, Node(start, None, 0, heuristic[start]))
    closed_list = set()

    while open_list:
        current = heapq.heappop(open_list)

        if current.state == goal:
            path = []
            while current:
                path.append(current.state)
                current = current.parent
            return path[::-1]

        closed_list.add(current.state)

        for neighbor, cost in graph[current.state]:
            if neighbor in closed_list:
                continue
            g = current.g + cost
            h = heuristic[neighbor]
            heapq.heappush(open_list, Node(neighbor, current, g, h))

    return None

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

print("A* Path:", a_star('A', 'G', graph, heuristic))
