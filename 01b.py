import operator
import sys
from collections import Counter
from functools import reduce

counter = Counter()

for line in sys.stdin:
  num = int(line)
  counter[num] += 1


def product(xs):
  return reduce(operator.mul, xs, 1)


def least_common(counter: Counter, n: int) -> list[tuple]:
  # supposedly a "common pattern" according to python docs
  return counter.most_common()[: -n - 1 : -1]


answer = product(num for num, _ in least_common(counter, 3))
print(answer)

