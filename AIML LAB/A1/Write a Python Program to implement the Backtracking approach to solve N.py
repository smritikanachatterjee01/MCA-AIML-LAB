def solve_n_queens(n):
    def backtrack(row, queens):
        if row == n:
            solutions.append(queens)
            return
        for col in range(n):
            if is_safe(row, col, queens):
                backtrack(row + 1, queens + [col])
    
    def is_safe(row, col, queens):
        for r, c in enumerate(queens):
            if c == col or abs(row - r) == abs(col - c):
                return False
        return True
    
    solutions = []
    backtrack(0, [])
    return solutions

# Example usage
n = 4
solutions = solve_n_queens(n)
print("RONALD JAMES - 12024006015038 - MCA-A")
print("---------------------------------------------------")
print(f"Solutions for {n}-queens problem:")
for i, solution in enumerate(solutions):
    print(f"Solution {i+1}: {solution}")