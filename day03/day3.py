# Advent of code 2026
# Day 3 Solution Written by Matthew Vilaysack
# 12/03/2026

# Open input.txt
with open("input.txt", "r") as f:
    # Sanitize the input rows
    rows = []
    for line in lines:
        line = line.strip()
        rows.append(line)

print(rows)


# Try to find squares within the bounds of the input rows and col of the input file.  

