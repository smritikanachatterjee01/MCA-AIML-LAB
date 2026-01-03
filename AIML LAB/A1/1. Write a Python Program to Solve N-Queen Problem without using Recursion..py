def solve_n_queens(n):
    stack = []
    solutions = []
    stack.append((0, []))  # (current_row, placed_queens)
    
    while stack:
        row, queens = stack.pop()
        if row == n:
            solutions.append(queens)
            continue
        for col in range(n):
            if is_safe(row, col, queens):
                new_queens = queens + [col]
                stack.append((row + 1, new_queens))
    
    return solutions

def is_safe(row, col, queens):
    for r, c in enumerate(queens):
        if c == col or abs(row - r) == abs(col - c):
            return False
    return True

# Example usage
n = 4
solutions = solve_n_queens(n)
print("RONALD JAMES - 12024006015038 - MCA-A")
print("---------------------------------------------------")
print(f"Solutions for {n}-queens problem:")
for i, solution in enumerate(solutions):
    print(f"Solution {i+1}: {solution}")