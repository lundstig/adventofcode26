COLORS = "roygbv"
N = len(COLORS)


instructions = input()


# Part 1
def distance(instructions: str) -> int:
  values = [0] + [COLORS.find(c) for c in instructions]
  return sum((b - a) if b > a else (N - a) + b for a, b in zip(values, values[1:]))


print(distance(instructions))

# Part 2
ORDER = COLORS[1:] + COLORS[0]
longest_instruction = "".join(sorted(instructions, key=lambda c: -ORDER.find(c)))
print(distance(longest_instruction))

