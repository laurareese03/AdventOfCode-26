import numpy as np

lines = np.loadtxt('map.txt', dtype=str, comments='?')
trees = np.array([list(a) for a in lines])

level_count = 0
offset_count = 0
for i in range(len(trees)-1):
  tree_spots = np.where(trees[i] == '#')[0]
  for j in tree_spots:
    # find all trees at or below level and to the right (do not include straight down)
    lower_trees = trees[i:, j+1:]
    rows, cols = np.where(lower_trees == '#')

    for k in range(len(rows)):
      bottom_row, bottom_col = i+cols[k]+rows[k]+1, j-rows[k]+cols[k]+1
      left_row, left_col = i+cols[k]+1, j-rows[k]

      if (left_col >= 0 and bottom_row < len(trees) and
            trees[bottom_row][bottom_col] == '#' and
            trees[left_row][left_col] == '#'):
        offset_count += 1

        if rows[k] == 0:
          level_count += 1

print(level_count, offset_count)