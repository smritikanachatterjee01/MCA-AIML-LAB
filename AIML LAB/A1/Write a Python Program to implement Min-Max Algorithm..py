def minimax(position, depth, maximizing_player):
    # Terminal condition: stop if depth is 0 or position is outside valid range
    if depth == 0 or position <= 0 or position >= 6:
        return position  # Evaluation function: return position as score

    if maximizing_player:
        max_eval = -float('inf')
        for child in [position - 1, position + 1]:
            eval = minimax(child, depth - 1, False)
            max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = float('inf')
        for child in [position - 1, position + 1]:
            eval = minimax(child, depth - 1, True)
            min_eval = min(min_eval, eval)
        return min_eval

# Main Execution
if __name__ == "__main__":
    print("RONALD JAMES - 12024006015038 - MCA-A")
    print("---------------------------------------------------")
    try:
        position = int(input("Enter starting position (1-5): "))
        if position < 1 or position > 5:
            raise ValueError("Position must be between 1 and 5.")
        depth = int(input("Enter search depth: "))
        if depth < 1:
            raise ValueError("Depth must be at least 1.")

        result = minimax(position, depth, True)
        print("\nMinimax value:", result)
    except ValueError as e:
        print("Invalid input:", e)
