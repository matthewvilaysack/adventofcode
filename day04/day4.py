# Advent of code 2026
# Day 4 Solution Written by Matthew Vilaysack
# 12/04/2026
#
# Each line is a short instruction written over and over, with some letters
# smudged into ?. Find the shortest instruction that could have made each line.
#
#   abcabcab  ->  abc   (abc, abc, then ab where the line got cut off)
#   ab?b      ->  ab    (the ? must have been an a)


def shortest_repeat(line):
    """Shortest start of the line that, repeated, rebuilds the whole line.

    Try lengths 1, 2, 3... For each one, check every letter matches the
    letter `length` spots before it.

        shortest_repeat("abcabcab")
          length 1: b != a, no
          length 2: c != a, no
          length 3: every letter matches the one 3 back, so "abc"
    """
    for length in range(1, len(line) + 1):
        works = True
        for i in range(length, len(line)):
            if line[i] != line[i - length]:
                works = False
                break
        if works:
            return line[:length]


def backtrack(line, letters):
    """Try every letter in every ? and return the shortest instruction.

    Fill the first ?, then call backtrack again on what's left. When there
    are no ? left, measure the line with shortest_repeat.

        backtrack("ab?b", {"a", "b"})
          ? = a  ->  abab  ->  "ab"
          ? = b  ->  abbb  ->  "abbb"
          shortest is "ab"
    """
    if "?" not in line:
        return shortest_repeat(line)

    best = None
    for ch in letters:
        filled = line.replace("?", ch, 1)
        answer = backtrack(filled, letters)
        if best is None or len(answer) < len(best):
            best = answer
    return best


def shortest_instruction(line):
    """The letters a ? could be are the letters already in the line.

    A line of only ? has no letters, so it stays "?" (length 1).
    """
    letters = set()
    for ch in line:
        if ch != "?":
            letters.add(ch)
    if len(letters) == 0:
        return "?"
    return backtrack(line, letters)


def solve():
    with open("input.txt", "r") as f:
        lines = f.read().strip().splitlines()

    total = 0
    for line in lines:
        instruction = shortest_instruction(line)
        print(f"{line} -> {instruction}")
        total += len(instruction)
    return total


print(solve())
