from functools import reduce

def max(x,y) : return x if x > y else y
lambda x, y : x if x > y else y

def listmax(lst) :
    result = reduce(lambda x,y : x if x > y else y, lst)
    # 또는 result = reduce(max, lst)
    return result

lst = [3,7,5,15,23,5,9]
maxVal = listmax(lst)
print(maxVal)