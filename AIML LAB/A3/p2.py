class AOStar:
    def __init__(self, graph, heuristic):
        self.graph = graph
        self.heuristic = heuristic
        self.solution = {}

    def ao_star(self, node):
        if node in self.solution:
            return self.solution[node]

        if node not in self.graph:
            self.solution[node] = (0, [])
            return (0, [])

        min_cost = float("inf")
        best_subgraph = None

        for subgraph in self.graph[node]:
            cost = 0
            nodes = []
            for child in subgraph:
                cost += self.heuristic[child]
                nodes.append(child)
            if cost < min_cost:
                min_cost = cost
                best_subgraph = nodes

        self.solution[node] = (min_cost, best_subgraph)

        for child in best_subgraph:
            self.ao_star(child)

        return self.solution[node]

# Example AND-OR Graph
graph = {
    'A': [['B', 'C'], ['D']],
    'B': [['E'], ['F']],
    'C': [['G']],
    'D': [['H']],
}
heuristic = {'A': 5, 'B': 3, 'C': 2, 'D': 4, 'E': 1, 'F': 2, 'G': 1, 'H': 2}

ao = AOStar(graph, heuristic)
print("="*50)
print("SMRITIKANA CHATTERJEE-12024006015046-MCA2A")
print("="*50)
print("AO* Solution Path:", ao.ao_star('A'))
