import numpy as np

lines = np.loadtxt('map.txt', dtype=str, comments='?')

trees = np.array([list(a) for a in lines])

count = 0
for k in range(len(trees)):
  line = trees[k]

  tree_spots = np.where(line == '#')[0]

  for i in range(len(tree_spots)-1):
    for j in range(i+1, len(tree_spots)):
      left_post, right_post = tree_spots[i], tree_spots[j]

      tree_dist = right_post-left_post

      if k + tree_dist < len(trees) and k + tree_dist < len(trees[0]):
        if trees[k+tree_dist][left_post] == '#' and trees[k+tree_dist][right_post] == '#':
          count += 1

print(count)