import numpy as np

lines = np.loadtxt('quick_sketch.txt', dtype=str, comments='?')
mainboard = np.array([list(a) for a in lines])

LEFT_CONNECTS = ['F', '-', 'L']
RIGHT_CONNECTS = ['J', '-', '7']
TOP_CONNECTS = ['F', '|', '7']
BOTTOM_CONNECTS = ['J', '|', 'L']

PRINT_TIMES = {
  '|': 2,
  '-': 3,
  'F': 5,
  '7': 7,
  'L': 11,
  'J': 13,
  '.': 0,
  '#': 0
}

def get_connecting_wire(connections):
  if 'top' in connections and 'left' in connections:
    return 'J'
  elif 'top' in connections and 'right' in connections:
    return 'L'
  elif 'top' in connections and 'bottom' in connections:
    return '|'
  elif 'left' in connections and 'right' in connections:
    return '-'
  elif 'left' in connections and 'bottom' in connections:
    return '7'
  elif 'right' in connections and 'bottom' in connections:
    return 'F'

def fix_wire(index):
  (a, b) = index

  connected_wires = [(a+1, b), (a-1, b), (a,b+1), (a, b-1)]
  for wire in connected_wires:
    if wire[0] < 0 or wire[1] < 0 or wire[0] >= len(mainboard) or wire[1] >= len(mainboard[0]):
      connected_wires.remove(wire)

  required_connections = []
  possible_connections = []

  # top
  top = (a-1, b)
  if top[0] >= 0:
    if mainboard[top] in TOP_CONNECTS:
      required_connections.append('top')
    elif mainboard[top] == '.':
      possible_connections.append('top')

  # bottom
  bottom = (a+1, b)
  if bottom[0] < len(mainboard):
    if mainboard[bottom] in BOTTOM_CONNECTS:
      required_connections.append('bottom')
    elif mainboard[bottom] == '.':
      possible_connections.append('bottom')

  # left
  left = (a, b-1)
  if left[1] >= 0:
    if mainboard[left] in LEFT_CONNECTS:
      required_connections.append('left')
    elif mainboard[left] == '.':
      possible_connections.append('left')

  # right
  right = (a, b+1)
  if right[1] < len(mainboard[0]):
    if mainboard[right] in RIGHT_CONNECTS:
      required_connections.append('right')
    elif mainboard[right] == '.':
      possible_connections.append('right')

  if len(required_connections) == 2:
    mainboard[index] = get_connecting_wire(required_connections)
  elif (len(required_connections) + len(possible_connections)) == 2:
    connections = required_connections + possible_connections
    mainboard[index] = get_connecting_wire(connections)

terminal = -1
while True:
  for i in range(len(mainboard)):
    for j in range(len(mainboard[0])):
      if mainboard[i,j] == '.':
        fix_wire((i,j))

  if np.count_nonzero(mainboard == '.') == terminal:
    break
  terminal = np.count_nonzero(mainboard == '.')

# find print time
time = 0
for i in range(len(mainboard)):
  for j in range(len(mainboard[0])):
    position_factor = 1 + i + j * 1000
    time += PRINT_TIMES[mainboard[i,j]] * position_factor

print(time)