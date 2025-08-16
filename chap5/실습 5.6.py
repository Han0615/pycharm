n = int(input("n의 값을 입력하세요 >> "))

factorial = 1
for index in range(1, n+1) :
    factorial *= index
    
print("1 ~ " + str(n) + "까지의 곱은 " + str(factorial) + "입니다")