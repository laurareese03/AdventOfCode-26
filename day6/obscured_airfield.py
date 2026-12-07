import numpy as np, queue as q, math, sys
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

# part b (maybe)
# according to reddit this is called trilateration
# and i would like to note for the record:
# I DID HAVE THIS IDEA BEFORE CONSULTING REDDIT (finally) (vindication)
coordinate_distances = []
for i in range(1,4):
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

print(coordinate_distances)
known_coordinates = [(47,30), (29,59), (56,35)]
possible_coordinates = []
for i in range(3):
  holding_coordinates = set()
  dist = coordinate_distances[i]
  for j in range(dist):
    a, b = known_coordinates[i]
    opposite = dist - j
    holding_coordinates.add((a+j, b+opposite))
    holding_coordinates.add((a+j, b-opposite))
    holding_coordinates.add((a-j, b-opposite))
    holding_coordinates.add((a-j, b+opposite))
  possible_coordinates.extend(holding_coordinates)

for coord in possible_coordinates:
  grid[coord] = 'O'
for center in known_coordinates:
  grid[center] = 'X'

for g in grid:
  print(''.join(g))


print(true_mid)