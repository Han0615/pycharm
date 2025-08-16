n = int(input("양의 정수 n의 값을 입력하세요"))

for p in range(2, n) :
    prime = 'y'
    for i in range(2, p) :
        if (p % i) == 0 : prime = 'n'; break
    if (prime == 'y') : print(str(p) + " ")