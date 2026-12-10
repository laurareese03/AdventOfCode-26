import numpy as np, queue as q

lines = open('region_map.txt').read().strip().split('\n\n')
regions = [line.split('\n') for line in lines]

combined_steps = []
for region in regions:
  region = np.array([list(a) for a in region])
  starts = np.where(region == '@')

  steps = []
  for j in range(len(starts[0])):
    index = (starts[0][j], starts[1][j])

    frontier = q.Queue()
    visited = []
    frontier.put((index, visited))

    while not frontier.empty():
      current, visited = frontier.get()
      visited = visited.copy()
      visited.append(current)

      if region[current] == 'S':
        steps.append(len(visited)-1)
      
      a,b = current
      adjacent = [(a+1,b), (a-1,b), (a,b+1), (a,b-1)]
      for i in adjacent:
        if a >= 0 and a < len(region) and b >= 0 and b < len(region[0]) and (region[i] == '.' or region[i] == 'S') and i not in visited:
          frontier.put((i, visited))

  combined_steps.append(sum(steps))

print(np.prod(combined_steps))