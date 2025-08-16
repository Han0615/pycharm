m = int(input("월 (1~12) ? "))

if (m == 1 or m == 3 or m == 5 or m == 7 or m == 8 or m == 10 or m == 12):
    print(str(m) + "월은 31일까지 입니다. ")
elif (m == 4 or m == 6 or m == 9 or m == 11):
    print(str(m) + "월은 30일까지 입니다. ")
elif (m == 2) :
    print(str(m) + "월은 28일까지 입니다. ")
else:
    print("허용되지 않는 월입니다. ")