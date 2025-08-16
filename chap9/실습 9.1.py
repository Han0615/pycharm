def getSum(inputs) :
    head, tail = inputs[0], inputs[1:]
    if (tail == []) : return head
    else :
        sum = head + getSum(tail)
        return sum

x = 0
inputs = []
while (x >= 0) :
    x = int(input("값 ? (음수이면 종료) "))
    if (x < 0): break;
    inputs.append(x)    # append() 함수로 inputs[] 리스트 끝에 새로운 요소 추가

sum = getSum(inputs)
print("총합 : " + str(sum))