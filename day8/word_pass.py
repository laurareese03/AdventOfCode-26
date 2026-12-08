# param today, param tomorrow, param forever
params = open('parameters.txt').read().strip().split('\n')

seed = params[0].split(' ')[1]
start = int(params[1].split(': ')[1])
length = int(params[2].split(': ')[1])

i = 0
while len(seed) < (start + length):
  seed += seed[i:(2*i)+1][::-1]
  i += 1
  print(len(seed))

print(seed[start-1:start-1+length])