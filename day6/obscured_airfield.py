import queue as q, math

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

print(true_mid)