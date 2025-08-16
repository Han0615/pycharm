x = int(input("1 보다 큰 수 ?"))
r = range(2,x)

for n in r :
    if (x % n == 0) : print("소수 아님"); exit()
print("소수임")