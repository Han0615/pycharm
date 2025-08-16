# factorial 함수 정의
def factorial(m) :
    factorial = 1
    for index in range(1, m + 1) :
        factorial *= index
    return factorial

# 함수 호출
n = int(input("n의 값을 입력하시오. "))
result = factorial(n)
print("1 ~ " + str(n) + "까지의 곱은 " + str(result) + "입니다.")