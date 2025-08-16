a = int(input("첫 번째 숫자(음수 가능) >> "))
b = int(input("두 번째 숫자(음수 가능) >> "))
c = input("연산 (a : 덧셈, s : 뺄셈, m : 곱셈, d : 나눗셈)을 선택하세요. ")

if c == "a":
    result = a + b
    print(result)
elif c == "s":
    result = a - b
    print(result)
elif c == "m":
    result = a * b
    print(result)
elif c == "d":
    result = a / b
    print(result)
else :
    print("허용되지 않은 문장입니다.")