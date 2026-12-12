import re

def matches_inequal(value, match):
  if match.group(1) == '>':
    return value > int(match.group(2))
  else:
    return value < int(match.group(2))

instructions = open('instructions.txt').read().strip().split('\n')

add_match = r'acc = acc \+ ((-)?\d+)'
subtract_match = r'acc = ((-)?\d+) - acc'
inequality_match = r'.* if acc (<|>) ((-)?\d+)'

init = 2026

for instruction in instructions:
  add_matches = re.match(add_match, instruction)
  inequality_matches = re.search(inequality_match, instruction)
  if not inequality_matches or matches_inequal(init, inequality_matches):
    if add_matches:
      init += int(add_matches.group(1))
    else:
      subtract_matches = re.search(subtract_match, instruction)
      init = int(subtract_matches.group(1)) - init

print(init)