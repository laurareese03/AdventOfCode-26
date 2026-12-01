ids = open('container_ids.txt').read().splitlines()

id_dict = dict()

for id_no in ids:
  if id_no in id_dict:
    id_dict[id_no] += 1
  else:
    id_dict[id_no] = 1

top_pairs = sorted(id_dict.items(), key=lambda item: item[1], reverse=True)[0:3]
bottom_pairs = sorted(id_dict.items(), key=lambda item: item[1])[0:3]

top_count = 1
for p in top_pairs:
  top_count *= int(p[0])

bottom_count = 1
for p in bottom_pairs:
  bottom_count *= int(p[0])

print(top_count, bottom_count)