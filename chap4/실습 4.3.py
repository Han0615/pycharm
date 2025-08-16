str1 = input("x 좌표값 >> ")
x = int(str1)
str2 = input("y 좌표값 >> ")
y = int(str2)

if x == 0 or y == 0:
    print("x 또는 y 좌표의 값이 0이라면 사분면을 계산할 수 없습니다")
elif x > 0 :
    if y > 0 :
        qud = 1
    else :
        qud = 4
    print("좌표 (" + str(x) + ", " + str(y) + ")의 분면은" + str(qud) + "분면입니다.")
else :
    if  y > 0 :
        qud = 2
    else :
        qud = 3
    print("좌표 (" + str(x) + ", " + str(y) + ")의 분면은" + str(qud) + "분면입니다.")
