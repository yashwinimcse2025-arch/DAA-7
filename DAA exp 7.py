import matplotlib.pyplot as plt


def is_safe(board, row, col):
    for prev_row in range(row):

        placed = board[prev_row]

        # Same column
        if placed == col:
            return False

        # Same diagonal
        if abs(prev_row - row) == abs(placed - col):
            return False

    return True


def solve_n_queens(n):

    board = [-1] * n
    solutions = []
    backtrack_count = [0]

    def backtrack(row):

        if row == n:
            solutions.append(board[:])
            return

        for col in range(n):

            if is_safe(board, row, col):

                board[row] = col

                backtrack(row + 1)

                # Backtrack
                board[row] = -1
                backtrack_count[0] += 1

    backtrack(0)

    return solutions, backtrack_count[0]


def display_board(solution, n):

    print(" +" + "---+" * n)

    for row in range(n):

        print(" |", end="")

        for col in range(n):

            if solution[row] == col:
                print(" Q |", end="")
            else:
                print(" . |", end="")

        print()
        print(" +" + "---+" * n)


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

n_values = [4, 6, 8]

solution_counts = []
backtrack_counts = []

for n in n_values:

    solutions, backtracks = solve_n_queens(n)

    solution_counts.append(len(solutions))
    backtrack_counts.append(backtracks)

    print(
        f"N={n}: {len(solutions)} solutions, "
        f"{backtracks} backtracks"
    )

    # Display all solutions only for N = 4
    if n == 4:

        print("\nAll solutions for 4-Queens:")

        for i, sol in enumerate(solutions, 1):

            print(f"\nSolution {i}: {sol}")

            display_board(sol, n)


# --------------------------------------------------
# GRAPH
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    n_values,
    solution_counts,
    marker="o",
    linewidth=2,
    label="Number of Solutions"
)

plt.plot(
    n_values,
    backtrack_counts,
    marker="s",
    linewidth=2,
    label="Backtracking Count"
)

plt.xlabel("Number of Queens (N)")
plt.ylabel("Count")
plt.title("N-Queens: Solutions and Backtracking")
plt.xticks(n_values)

plt.legend()
plt.grid(True)

plt.show()