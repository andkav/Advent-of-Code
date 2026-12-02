order = {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
f = open('day2/input.txt')
program = str(f.read())
steps = 2
def mod(a, b):
    return ((a-1)%b)+1

for i in range(len(program)-1):
    steps += mod(order[program[i+1]] - order[program[i]], 6)
print(steps)

#part 2
order['r'] = 7
transformed = ''
for char in program:
    transformed += str(order[char])
transformed = sorted(transformed, reverse=True)

steps = 6
for i in range(len(transformed)-1):
    steps += mod(int(transformed[i+1]) - int(transformed[i]), 6)
print(steps)