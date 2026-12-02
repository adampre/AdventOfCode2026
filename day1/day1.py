from collections import Counter
from heapq import nlargest, nsmallest
from math import prod

with open('day1/input.txt','r') as f:
    counter = Counter(int(x) for x in f)

# problem 1 
print(prod(nlargest(3, counter, key=counter.get)))

# problem 2 
print(prod(nsmallest(3, counter, key=counter.get)))