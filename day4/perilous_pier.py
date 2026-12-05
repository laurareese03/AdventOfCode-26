import numpy as np

barcodes = open('barcodes.txt').read().strip().split('\n')

def check_column(code, instr_len):
  for i in range(instr_len):
    letters = set(code[i::instr_len])
    if len(letters) == 1 or len(letters) == 2 and '?' in letters:
      continue
    else: 
      return False

  return True

total = 0
for code in barcodes:
  cont = True
  instruction_length = 1
  while not check_column(code, instruction_length):
    instruction_length += 1
    
  total += instruction_length

print(total)