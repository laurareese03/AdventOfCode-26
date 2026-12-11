import numpy as np, queue as q

lines = open('region_map.txt').read().strip().split('\n\n')
regions = [line.split('\n') for line in lines]
depth_regions = []

def set_depth_region(region):
  region = np.array([list(a) for a in region], dtype=object)
  depth_region = region.copy()
  np_ends = np.where(region == 'S')
  ends = [(int(np_ends[0][i]), int(np_ends[1][i])) for i in range(len(np_ends[0]))]

  for e in ends:
    frontier = q.Queue()
    frontier.put((e,0))
    visited = []

    while not frontier.empty():
      (current,depth) = frontier.get()

      if current not in visited:
        visited.append(current)

        depth_region[current] = int(depth)

        adjacent = [(1,0), (-1,0), (0,1), (0,-1)]
        for i in range(len(adjacent)):
          adjacent_index = tuple(np.add(np.array(adjacent[i]), np.array(current)).tolist())
          if region[adjacent_index] != '#' and adjacent_index not in visited:
            frontier.put((adjacent_index, depth + 1))

  return depth_region

def heuristic(current_positions, depth_region):
  steps = []
  for pos_ind in current_positions:
    steps.append(depth_region[pos_ind])
  return max(steps)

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

part_a = np.prod(combined_steps)

# now for concurrent steps
global_visited = dict()
glob_vis = []

steps = []
for region in regions:
  region = np.array([list(a) for a in region])
  np_starts = np.where(region == '@')
  starts = [(np_starts[0][i].item(), np_starts[1][i].item()) for i in range(len(np_starts[0]))]
  for start in starts:
    region[start] = '.'
  np_ends = np.where(region == 'S')
  depth_region = set_depth_region(region)
  ends = [(np_ends[0][i].item(), np_ends[1][i].item()) for i in range(len(np_ends[0]))]

  frontier = q.PriorityQueue()
  visited = []
  frontier.put((heuristic(starts, depth_region), (starts, visited, 0)))

  while not frontier.empty():
    dist, (current, visited, traveled) = frontier.get()
    traveled += 1
    visited = visited.copy()

    global_visited[str(current)] = min(global_visited.setdefault(str(current),1000), len(visited))

    if current not in glob_vis:
      visited.append(current)
      glob_vis.append(current)

      current_positions = [region[i] for i in current]

      if set(current_positions) == set('S'):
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
        # try to prune- if len(visited) and index are the same, don't even add it
        if set(adjacent_positions) != set('#') and next_step_indexes not in visited and (str(next_step_indexes) not in global_visited or global_visited[str(next_step_indexes)] > len(visited)):
          frontier.put((traveled + heuristic(next_step_indexes,depth_region), (next_step_indexes, visited, traveled)))

print(part_a, np.prod(steps))