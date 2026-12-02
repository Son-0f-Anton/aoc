import math 

inp = [] 
f = open('input.txt', 'r')

for x in f:
    inp.append(int(x))
count = [0] * 1000
# print(len(count))
for i in inp:
    # print(i)
    count[i] += 1 

# print(max(count))
print(math.prod([i for i,j in sorted(enumerate(count), key = lambda x: x[1], reverse=True)[0:3]]))









