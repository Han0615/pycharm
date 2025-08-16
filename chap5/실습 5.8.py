n = int(input("양의 정수 n의 값을 입력하세요"))

if n == 1: print("소수가 아닙니다"); exit(0)
prime = 'y'
for i in range(2, n) :
    if (n % i) == 0 : prime = 'n'; break # 만약 7을 입력했다면 7 % 1, 7 % 2, ... 7 % i(6) 까지 진행하여 소수 확인

if (prime == 'y') : print("소수입니다")
else : print("소수가 아닙니다")