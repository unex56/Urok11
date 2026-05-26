import random
mat1 = [[random.randint(1,100) for j in range(10)] for i in range(10)]
mat2 = [[random.randint(1,100) for k in range(10)] for l in range(10)]
res = [[mat1[z][x] + mat2[z][x] for z in range(10)] for x in range(10)]
for row in res:
    print(row)