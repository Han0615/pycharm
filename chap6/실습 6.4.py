def add(arg1, arg2, *others) :  # 가변 매개변수 선언
    sum = arg1 + arg2
    for arg in others :
        sum += arg
    return sum

s = add(2,3); print(s)
s = add(2,3,5,7); print(s)