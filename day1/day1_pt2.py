import math 

inp = [] 
f = open('input.txt', 'r')

for x in f:
    inp.append(int(x))
print(min(inp))
count = [-1] * 1000

for i in inp:
    # print(i)
    if count[i] >= 1:
        count[i] += 1
    else:
        count[i] = 1 

# print(max(count))
count = sorted(enumerate(count), key = lambda x: x[1])

prod = 1 
c = 0 
for i,j in count:
    if i < 100 or j == -1:
        continue
    print(i, j)
    c = c + 1 
    prod = i * prod
    if c == 3:
        break 
print(prod)










