import math

# param today, param tomorrow, param forever
params = open('parameters.txt').read().strip().split('\n')

seed = params[0].split(' ')[1]
start = int(params[1].split(': ')[1])
length = int(params[2].split(': ')[1])
mega_start = 100000000000000 + start
initial_seed_length = len(seed)

# a jupyter notebook would be so helpful for this lol
i = 0
while len(seed) < 27000000:
  seed += seed[i:(2*i)+1][::-1]
  i += 1

close_password = seed[start-1:start-1+length]

# theory here was we could find the early chunk of password that part b pulls from since  
# the far away end of the password grows as an arithmetic sequence which is determined 
# from an incremental position in the grown seed
# should be easy, right?
# (never EVER think that its NEVER easy)
# (really jinxed myself saying "oh lol i can code the problems once i have an idea where to go" LIES)

def solve_square_root(a,b,c):
  d = b**2-4*a*c # discriminant

  x1 = (-b+math.sqrt(b**2-4*a*c))/2*a
  x2 = (-b-math.sqrt(b**2-4*a*c))/2*a

  return x1 if x1>0 else x2

root = solve_square_root(1,1,(-2*10**14) - start)
skip_start = math.floor(root)
summation = sum(range(skip_start+1)) # calculates through step 14142136
last_sum_start_point = summation + initial_seed_length
offset = mega_start - last_sum_start_point - 1 # I hate off by 1s
distant_password = seed[2*skip_start-offset:2*(skip_start)-offset-length:-1]

print(close_password, distant_password)

# the code that i used to fix my GARBAGE code calculated the *starting* index of
# *each* letter in the password recursively. to be fair, it was very quick. i don't
# care enough right now to try that. maybe later.