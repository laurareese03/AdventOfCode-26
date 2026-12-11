import numpy as np, queue as q

def heuristic(current_positions):
  steps = []
  for pos_ind in current_positions:
    frontier = q.Queue()
    visited = []
    frontier.put((pos_ind, visited))

    while not frontier.empty():
      current, visited = frontier.get()
      visited = visited.copy()
      visited.append(current)

      if region[current] == 'S':
        steps.append(len(visited)-1)
      
      a,b = current
      adjacent = [(a+1,b), (a-1,b), (a,b+1), (a,b-1)]
      for i in adjacent:
        if (region[i] == '.' or region[i] == 'S') and i not in visited:
          frontier.put((i, visited))
  return max(steps)

lines = open('region_map.txt').read().strip().split('\n\n')
regions = [line.split('\n') for line in lines]

# combined_steps = []
# for region in regions:
#   region = np.array([list(a) for a in region])
#   starts = np.where(region == '@')

#   steps = []
#   for j in range(len(starts[0])):
#     index = (starts[0][j], starts[1][j])

#     frontier = q.Queue()
#     visited = []
#     frontier.put((index, visited))

#     while not frontier.empty():
#       current, visited = frontier.get()
#       visited = visited.copy()
#       visited.append(current)

#       if region[current] == 'S':
#         steps.append(len(visited)-1)
      
#       a,b = current
#       adjacent = [(a+1,b), (a-1,b), (a,b+1), (a,b-1)]
#       for i in adjacent:
#         if a >= 0 and a < len(region) and b >= 0 and b < len(region[0]) and (region[i] == '.' or region[i] == 'S') and i not in visited:
#           frontier.put((i, visited))

#   combined_steps.append(sum(steps))

# print(np.prod(combined_steps))

# now for concurrent steps
steps = []

for region in regions:
  region = np.array([list(a) for a in region])
  np_starts = np.where(region == '@')
  starts = [(np_starts[0][i].item(), np_starts[1][i].item()) for i in range(len(np_starts[0]))]
  for start in starts:
    region[start] = '.'
  np_ends = np.where(region == 'S')
  ends = [(np_ends[0][i].item(), np_ends[1][i].item()) for i in range(len(np_ends[0]))]

  frontier = q.PriorityQueue()
  visited = []
  frontier.put((heuristic(starts), (starts, visited)))

  while not frontier.empty():
    dist, (current, visited) = frontier.get()
    visited = visited.copy()
    visited.append(current)

    current_positions = [region[i] for i in current]

    if set(current_positions) == set('S'):
      print(len(visited)-1)
      steps.append(len(visited)-1)
      break
    
    adjacent = [(1,0), (-1,0), (0,1), (0,-1)]
    for i in adjacent:
      adjacent_indexes = [tuple(np.add(np.array(i), np.array(pos)).tolist()) for pos in current]
      next_step_indexes = []
      for j in range(len(adjacent_indexes)):
        if region[adjacent_indexes[j]] == '#':
          next_step_indexes.append(current[j])
        else:
          next_step_indexes.append(adjacent_indexes[j])
      adjacent_positions = [region[ind] for ind in next_step_indexes]
      if ('.' in adjacent_positions or 'S' in adjacent_positions) and next_step_indexes not in visited:
        frontier.put((dist + heuristic(next_step_indexes), (next_step_indexes, visited)))

print(np.prod(steps))