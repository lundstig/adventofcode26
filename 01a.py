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


answer = product(num for num, _ in counter.most_common(3))
print(answer)

