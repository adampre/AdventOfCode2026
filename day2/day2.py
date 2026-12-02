from collections import Counter
from itertools import islice

with open('day2/input.txt','r') as f:
    data = f.read()

key = ['r', 'o', 'y', 'g', 'b', 'v']
current = 'r'
distance = 0

for new in data: 
    distance += ((key.index(new) - key.index(current) - 1) % 6) + 1
    current = new

# problem 1
print(distance)

# problem 2 (gredy algo)
counter = Counter(data)

longest_distance = counter['r'] * 6
for waypoint in islice(reversed(key), len(key) - 1):
    longest_distance += (counter[waypoint] * 6) - 1

print(longest_distance)