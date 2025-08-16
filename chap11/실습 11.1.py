try :
    print("First statement of try block")
    num = 4
    print(num)
except ZeroDivisionError:
    print("Divide by zero")
else :
    print("else 절 내 ...")
finally:
    print("finally 절 내 ...")

print("try-except 문장 밖 ...")


try :
    print("First statement of try block")
    num = 4 / 0     # 예외 발생 -> except ZeroDivisionError 발생
    print(num)
except ZeroDivisionError:
    print("Divide by zero")
else :
    print("else 절 내...")

print("try-except 문장 밖 ...")