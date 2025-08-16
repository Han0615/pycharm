import re

exp = input("사칙 연산식 입력(예: 3 + 5): ")
m = re.search(r"[+-/*]", exp)
op = exp[m.start():m.end()]
words = re.split("[+-/*]", exp)
res=0
if (len(words) != 2): print("형식이 틀립니다. 연산자와 피연산자의 개수가 3이어야 합니다")
else:
    operand1 = int(words[0])
    operand2 = int(words[1])
    if (op == "+"): res = operand1 + operand2
    elif (op == "-"): res = operand1 - operand2
    elif (op == "*"): res = operand1 * operand2
    else: res = operand1 / operand2

print("결과 : " + str(res))