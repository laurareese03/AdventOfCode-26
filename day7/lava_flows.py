import re

instructions = open('location_instructions.txt').read().strip().split('\n')

locations = dict()

terminal = 0
shovel_location, x_location = (0,0),(0,0)
while not len(instructions) == 0:
  for instruction in instructions:
    expression = r'([A-Z]+|SHOVEL) is .*'
    location_name = re.match(expression, instruction).group(1)
    if 'is at' in instruction:
      expression = r'.* (\d+),(\d+).*'
      searched = re.match(expression, instruction)
      locations[location_name] = (int(searched.group(1)), int(searched.group(2)))
      instructions.remove(instruction)
    elif 'from' in instruction:
      expression = r'.* ((\+|\-)\d+),((\+|\-)\d+) from ([A-Z]+)'
      searched = re.match(expression, instruction)
      from_val = searched.group(5)
      x_diff, y_diff = searched.group(1), searched.group(3)
      x_diff = int(x_diff[1:]) if x_diff[0] == '+'  else -1 * int(x_diff[1:])
      y_diff = int(y_diff[1:]) if y_diff[0] == '+'  else -1 * int(y_diff[1:])
      if from_val in locations:
        locations[location_name] = (locations[from_val][0] + x_diff, locations[from_val][1] + y_diff)
        instructions.remove(instruction)
    elif 'between' in instruction:
      expression = r'.* between ([A-Z]+) and ([A-Z]+)'
      searched = re.match(expression, instruction)
      a, b = searched.group(1), searched.group(2)
      if a in locations and b in locations:
        x_diff = locations[b][0] - locations[a][0] 
        y_diff = locations[b][1] - locations[a][1]
        locations[location_name] = (locations[a][0] + x_diff // 2, locations[a][1] + y_diff // 2)
        instructions.remove(instruction)
    else:
      print('you fucked up')

  if 'SHOVEL' in locations:
    shovel_location = locations['SHOVEL']
    break

print(shovel_location, x_location)