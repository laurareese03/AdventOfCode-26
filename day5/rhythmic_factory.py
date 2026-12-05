import re, numpy as np, math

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
buttons = ['']

for button in text:
  buttons.append(re.search(r'\[(.*)\]', button).group(1))

reached_values = set()

for i in range(len(buttons)**3):
  checks = [int(j) for j in list(str(np.base_repr(i, base=len(buttons), padding=3))[-3:])]

  value = 0
  for check in checks:
    button = buttons[check]
    value = act_buttons(button, value)

  reached_values.add(value)

total = 0
for i in reached_values:
  total += i

print(total)

print(sum(range(9999)))