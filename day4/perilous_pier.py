import numpy as np

barcodes = open('barcodes.txt').read().strip().split('\n')

def check_combos(code):
  checking_letters = set(code)
  checking_letters.remove('?')
  checking_letters = list(checking_letters)
  smallest = len(code)

  q_index = [i for i, ltr in enumerate(code) if ltr == '?']

  for i in range(len(checking_letters) ** len(q_index)):
    hold_alts = [int(i) for i in list(str(np.base_repr(i, base=len(checking_letters), padding=len(q_index)))[-(len(q_index)):])]
    hold_code = code
    for j in range(len(hold_alts)):
      hold_code = hold_code[:q_index[j]] + checking_letters[hold_alts[j]] + hold_code[q_index[j]+1:]

    smallest = min(smallest, find_smallest_subset(hold_code))

  return (smallest)

def find_smallest_subset(code):
  for i in range(1, len(code) + 1):
    substring = code[:i]
    repeats = (len(code) // len(substring)) + 1

    if (substring * repeats)[:len(code)] == code:
      return len(substring)

def get_code_length(code):
  code = code.strip('?')
  if code == '':
    return 1
  elif '?' not in code:
    subset = find_smallest_subset(code.strip('?'))
    return subset
  elif len(set(code)) == 2:
    return 1
  # elif set(code[1:-1]) == set('?'):
  #   set_len = 0
  #   if len(code) % 2 == 0:
  #     set_len = 2
  #   else:
  #     set_len = (len(code) + 1) / 2
  #   return set_len
  elif len(set(code)) == len(code):
    return len(code)
  else:
    set_len = check_combos(code)
    return check_combos(code)

total = 0
for code in barcodes:
  print(code, get_code_length(code))
  total += get_code_length(code)

print(total)

# 8239 too high