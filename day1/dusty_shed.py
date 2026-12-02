from functools import reduce
import operator

ids = [int(x) for x in open('container_ids.txt').readlines()]
id_dict = dict()

# build dict of counts per id
for id_no in ids:
  id_dict[id_no] = id_dict.get(id_no, 0) + 1

# sort dict
sorted_ids = [x[0] for x in sorted(id_dict.items(), key=lambda item: item[1])]

# multiply last/first 3 and print
print(reduce(operator.mul, sorted_ids[-3:]), reduce(operator.mul, sorted_ids[:3]))