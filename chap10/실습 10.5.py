import numpy as np

a = np.random.randint(0,100,10)
print("변경 전 : ", end="")
for e in a: print(e, end=" ")
print()

for i in range(len(a)): a[i] += 1

print("변경 후 : ", end="")
for e in a: print(e, end=" ")
print()


def printArray(msg, a):
    print(msg, end="")
    for e in a: print(e, end=" ")
    print()

def increaseArray(a):
    for i in range(len(a)): a[i] += 1

a = np.random.randint(0,100,10)
printArray("변경 전 : ", a)
increaseArray(a)
printArray("변경 후 : ", a)