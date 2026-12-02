program = open('program.txt').read().strip()

order = 'roygbv'
previous = 'r'
program_count = 0

for current in program:
  program_count += (order.index(current) - order.index(previous)) % 6 or 6

  previous = current

alphabet = 'rvbgvyo'
sorted_count = 0
previous = 'r'
program = sorted(program, key=lambda word: [alphabet.index(c) for c in word])

for current in program:
  sorted_count += (order.index(current) - order.index(previous)) % 6 or 6

  previous = current

print(program_count, sorted_count)