# Advent of code 2026
# Day 3 Solution Written by Matthew Vilaysack
# 12/03/2026

# Open input.txt


def solve():

    with open("input.txt", "r") as f:
        # Read the file as a string, strip the new line/spaces, and then split each line as its own row
        grid = f.read().strip().splitlines()

        # Try to find squares within the bounds of the input rows and col of the input file.
        # x x x x
        # x x x x
        # x x x x
        # x x x x
        N_ROWS = len(grid)
        N_COLS = len(grid[0])
        count_squares = 0

        for row in range(N_ROWS):
            for col in range(N_COLS):
                # The bounding box takes on the smaller of the length and width to calculate a square
                box_bound = min(N_ROWS - row, N_COLS - col)
                for i in range(1, box_bound):
                    # if grid[row][col] == "#":
                    top_left = grid[row][col]
                    top_right = grid[row][col + i]
                    bot_left = grid[row + i][col]
                    bot_right = grid[row + i][col + i]
                    if (
                        top_left == "#"
                        and top_right == "#"
                        and bot_left == "#"
                        and bot_right == "#"
                    ):
                        count_squares += 1
        return count_squares


print(solve())
