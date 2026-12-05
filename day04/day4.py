# Advent of code 2026
# Day 4 Solution Written by Matthew Vilaysack
# 12/04/2026

from pathlib import Path


def shortest_instr(line):
    # Try each period length; the line is valid if every char matches the one a period back
    for period in range(1, len(line) + 1):
        valid = True
        for i in range(period, len(line)):
            if line[i] != line[i - period]:
                valid = False
                break
        if valid:
            return line[:period]


def backtrack(line, letters):
    # Base case: no '?' left, so measure the repeating instruction
    if "?" not in line:
        return shortest_instr(line)

    # Fill the first '?' with every candidate letter and keep the shortest result
    shortest = None
    for ch in letters:
        sofar = line.replace("?", ch, 1)
        candidate = backtrack(sofar, letters)
        if shortest is None or len(candidate) < len(shortest):
            shortest = candidate

    return shortest


def generate_shortest_instruction(line):
    letters = {ch for ch in line if ch != "?"}

    # A line of only '?' repeats a single character
    if not letters:
        return 1

    return len(backtrack(line, letters))


def solve():
    with open(Path(__file__).parent / "input.txt") as f:
        lines = f.read().strip().splitlines()

    return sum(generate_shortest_instruction(line) for line in lines)


print(solve())
