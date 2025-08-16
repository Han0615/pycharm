def f1(x) : return 3 * x + 5    # 20
def f2(x) : return -7 * x + 4   # -31
def f3(x) : return 4 * x - 6    # 14

def add_functions(fun1, fun2, x) :
    return fun1(x) + fun2(x)

x = 5
y1 = add_functions(f1, f2, x); print(y1)
y2 = add_functions(f1, f3, x); print(y2)