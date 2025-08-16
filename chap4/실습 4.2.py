str1 = input("첫 번째 숫자(음수 가능) >> ")
num1 = int(str1)
str2 = input("두 번째 숫자(음수 가능) >> ")
num2 = int(str2)
str3 = input("세 번째 숫자(음수 가능) >> ")
num3 = int(str3)

if (num1 > num2) :
    if (num2 > num3) :
        meadianVal = num2
    elif (num1 > num3) :
        meadianVal = num3
    else :
        meadianVal = num1
else :
    if num1 > num3 :
        meadianVal = num1
    elif num2 > num3 :
        meadianVal = num3
    else :
        meadianVal = num2

print("중간 값 : " + str(meadianVal))