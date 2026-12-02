COLORS = "roygbv"


def at(x: int) -> str:
  return COLORS[x % len(COLORS)]


instructions = input()


# Part 1
def distance(instructions: str) -> int:
  pos = 0
  for c in instructions:
    pos += 1
    while at(pos) != c:
      pos += 1
  return pos


print(distance(instructions))


# Part 2
ORDER = COLORS[1:] + COLORS[0]
longest_instruction = "".join(sorted(instructions, key=lambda c: -ORDER.find(c)))
print(distance(longest_instruction))

