program = open('program.txt').read().strip()

order = 'roygbv' # used for indexing (how far to next letter)
alphabet = 'rvbgyo' # used to find maximum distance

def get_count(program):
  previous = 'r'
  count = 0

  for current in program:
    count += (order.index(current) - order.index(previous)) % 6 or 6 # there should be a 1 index modulo
    previous = current

  return count

sorted_program = sorted(program, key=lambda word: [alphabet.index(c) for c in word])

print(get_count(program), get_count(sorted_program))

# could we also for part b simply:
#   1. count the total number of each letter
#   2. multiply the count of each letter (minus 1) by 6
#   3. add 5 for each change in letter
#   4. ????
#   5. profit
# there would likely be some off by one errors in that one, but provided counting
# is quicker than sorting, it could be more efficient...
# also should probably memoize the index of each letter but ehhhhhhhhhh