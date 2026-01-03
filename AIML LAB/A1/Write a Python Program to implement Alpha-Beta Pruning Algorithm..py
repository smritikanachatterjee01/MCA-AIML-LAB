def alphabeta(position, depth, alpha, beta, maximizing_player):
    # Terminal condition
    if depth == 0 or position <= 0 or position >= 6:
        return position  # Evaluation function: just return the position

    if maximizing_player:
        max_eval = -float('inf')
        for child in [position - 1, position + 1]:
            eval = alphabeta(child, depth - 1, alpha, beta, False)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break  # Beta cut-off
        return max_eval
    else:
        min_eval = float('inf')
        for child in [position - 1, position + 1]:
            eval = alphabeta(child, depth - 1, alpha, beta, True)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break  # Alpha cut-off
        return min_eval

# Main Execution
if __name__ == "__main__":
    print("RONALD JAMES - 12024006015038 - MCA-A")
    print("---------------------------------------------------")
    try:
        position = int(input("Enter starting position (1-5): "))
        if position < 1 or position > 5:
            raise ValueError("Position must be between 1 and 5.")
        depth = int(input("Enter search depth (positive integer): "))
        if depth < 1:
            raise ValueError("Depth must be at least 1.")

        result = alphabeta(position, depth, -float('inf'), float('inf'), True)
        print("\nAlpha-Beta value:", result)
    except ValueError as e:
        print("Invalid input:", e)
