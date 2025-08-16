import random

x = random.randint(0, 1000)
y = x % 101
print(str(x) + " => " + str(y))

y = x % 101 + 1
print(str(x) + " => " + str(y))


random.seed(3)
x = random.randint(1,100)
y = random.randint(1,100)
z = random.randint(1,100)