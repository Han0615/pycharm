def f1(x) : return 3 * x + 5
def f2(x) : return -7 * x + 4
def f3(x) : return 4 * x - 6

def add_functions(fun1, fun2) :
    def new_function(x) :
        return fun1(x) + fun2(x)
    return new_function

g1 = add_functions(f1, f2)
g2 = add_functions(f1, f3)

y1 = g1(5); print(y1)
y2 = g2(5); print(y2)