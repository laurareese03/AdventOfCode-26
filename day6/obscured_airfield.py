import numpy as np, queue as q, math, sys, collections
np.set_printoptions(threshold=sys.maxsize)
grid = np.full((100, 100), '.')

instructions = open('instruction_manual.txt').read().strip().split('\n')

instructions = [instruction.split('-') for instruction in instructions]
network = dict()

for instruction in instructions:
  matches = [int(i) for i in instruction[1].split(',')]
  key = int(instruction[0])

  for match in matches:
    network.setdefault(key, []).append(match)
    network.setdefault(match, []).append(key)

edges = []
for key in network:
  if len(network[key]) == 2:
    edges.append(key)

# bfs from edges
diagonals = []
for edge in edges:
  frontier = q.Queue()
  frontier.put((edge, 1))
  visited = []
  mid_visited = []
  mid_value = math.sqrt(len(network))

  while not frontier.empty():
    (current, depth) = frontier.get()

    if current not in visited:
      visited.append(current)
      if depth == mid_value:
        mid_visited.append(current)
      for node in network[current]:
        frontier.put((node, depth+1))

  diagonals += mid_visited


true_mid = -1
for d in diagonals:
  if diagonals.count(d) == 4:
    true_mid = d
    break

# part b 
# god this is awful
# plan was to try and use triangualtion because, as we all know, you can find a point if you know
# 3 non linear points and the distance from each point to the location you're trying to spot
# BUT BUT BUT
# that doesn't work when the distance is given in manhattan distance :(
# in this case, we end up with a line of solutions, only one of which is correct.

# NOW it would've been valid of me to really brute force part b and submit every possible combo the code
# spit back out at me, but I'm a big believer in making sure the code spits out exactly one correct answer
# (there's something wrong in my brain for sure)
# SO we calculate BY HAND (replacing the 2026 in line 80) to find OTHER nodes that can be triangulated, 
# and added those until we have enough points to say with finality that 2026 has only 1 solution.
# TBD: automate finding the exact locations we can with the 3 given points and add those to the list
# and keep running until 2026 return with only 1 valid option

known_coordinates = [(47,30),(29,59),(56,35), (58,33),(43,30), (54,42),(51,65)]
known_nodes = [1,2,3, 729, 731, 1001,1501]
coordinate_distances = []
for i in known_nodes:
  frontier = q.Queue()
  frontier.put((i, 0))
  visited = []

  while not frontier.empty():
    (current, depth) = frontier.get()

    if current not in visited:
      visited.append(current)
      if current == 2026:
        coordinate_distances.append(depth)
      for node in network[current]:
        frontier.put((node, depth+1))

possible_coordinates = []
for i in range(len(known_nodes)):
  holding_coordinates = set()
  dist = coordinate_distances[i]
  for j in range(dist+1):
    a, b = known_coordinates[i]
    opposite = dist - j
    holding_coordinates.add((a+j, b+opposite))
    holding_coordinates.add((a+j, b-opposite))
    holding_coordinates.add((a-j, b-opposite))
    holding_coordinates.add((a-j, b+opposite))
  possible_coordinates.extend(holding_coordinates)

poss = []
for coord in set(possible_coordinates):
  if possible_coordinates.count(coord) == len(known_coordinates):
    poss.append(coord)
  
print(true_mid, poss[0])