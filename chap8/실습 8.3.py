statement = input("숫자들을 공백으로 구분하여 입력 : ")
split = statement.split(" ")

sum = 0
for s in split:
    sum += int(s)
print("합 : " + str(sum))