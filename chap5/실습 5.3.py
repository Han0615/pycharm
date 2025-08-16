cont = 'y'

while (cont == 'y') :
    c = input("연산 (a:덧셈, s:뺄셈, m:곱셈, d:나눗셈, q:종료)을 선택하세요. ")

    if (c == 'q') :
        print("종료")
        cont = 'n'
    elif (c != 'a' and c != 's' and c!= 'm' and c != 'd') :
        print("허용되지 않는 문자")
    else :
        a = int(input("첫 번째 숫자 (음수 가능) >> "))
        b = int(input("두 번째 숫자 (음수 가능) >> "))

        if (c == 'a') : result = a + b
        elif (c == 's') : result = a - b
        elif (c == 'm') : result = a * b
        elif (c == 'd') : result = a / b

        print("연산 결과는 " + str(result))