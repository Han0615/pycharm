n = int(input("n의 값을 입력하세요 >> "))

sum = 0;
for i in range(3, n+1, 3) :
    sum = sum + i
print(str(n) + "까지 3의 배수의 합은" + str(sum))