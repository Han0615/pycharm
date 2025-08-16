def swap(x,y):
    tmp = x
    x = y
    y = tmp
    return x,y
data1 = 7
data2 = 5
data1, data2 = swap(data1, data2)
print(data1, data2)