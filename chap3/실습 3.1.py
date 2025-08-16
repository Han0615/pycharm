secondsStr = input("숫자 입력 >> ")
i = int(secondsStr)

hour = i//3600
minute = (i%3600)//60
second = ((i%3600)//60)//60

print(str(hour) + "시", str(minute) + "분", str(second) + "초")