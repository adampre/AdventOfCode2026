from collections import Counter
from heapq import nlargest, nsmallest
from math import prod

with open('day1/input1.txt','r') as f:
    counter = Counter(int(x) for x in f)

print(prod(nlargest(3, counter, key=counter.get)))
print(prod(nsmallest(3, counter, key=counter.get)))