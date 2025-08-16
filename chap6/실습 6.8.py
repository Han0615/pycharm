def check_multiple(n) : return (n % 3) == 0
lambda n : (n % 3) == 0

def filter_multiples(lst) :
    result = filter(lambda n : n % 3 == 0, lst)
    # 또는 result = filter(check_multiple, lst)
    return list(result)

lst = [1,2,3,4,5,6,7,8,9]
sublist = filter_multiples(lst)
print(sublist)