import re, numpy as np, math, queue

def act_buttons(button, value):
  if button == '':
    value = value # for the principle of the matter
  elif button == 'oct':
    value = int(str(oct(value))[2:])
  elif button == 'bksp':
    removed = str(value)[:-1]
    value = 0 if removed == '' else int(removed)
  elif '/' in button:
    value = math.floor(value / float(re.search(r'/([0-9]+)', button).group(1)))
  elif '*' in button:
    value = value * int(re.search(r'\*([0-9]+)', button).group(1))
  elif '->' in button:
    matches = re.search(r'([0-9]+)->([0-9]+)', button)
    old, new = matches.group(1), matches.group(2)
    value = int(str(value).replace(old, new))
  else: # [A]
    if str(value) == '0': value = ''
    value = int(str(value) + button)

  return value

text = open('buttons.txt').read().strip().split(' ')
buttons = []

for button in text:
  buttons.append(re.search(r'\[(.*)\]', button).group(1))

frontier = queue.Queue()
frontier.put((0, 0))
max_visited = set()
visited = set()
iteration = 0

while not frontier.empty():
  (current, depth) = frontier.get()

  if current in visited:
    continue

  visited.add(current)
  if depth <= 3:
    max_visited.add(current)

  for button in buttons:
    new_value = act_buttons(button, current)
    if new_value not in visited and new_value < 10000:
      frontier.put((new_value, depth + 1))

print(sum(max_visited), sum(visited))