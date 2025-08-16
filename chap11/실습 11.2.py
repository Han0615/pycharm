try :
    try :
        print("내부 try 블록1")
        b = 5/0
        print(b)
    except ZeroDivisionError:
        print("내부 except 블록1")
    try :
        print("내부 try 블록2")
        b = 5/0
        print(b)
    except NameError as e2 :    # 예외 상황과 맞지 않는 예외 타입 이므로 바깥 except ZeroDivisionError 발생
        print("내부 except 블록2")

    print("내부 try-except 문 밖 ... ")
except ZeroDivisionError as e3 :
    print("Arithmetic Exception")
    print("바깥 except 블록1")
except Exception as e4 :
    print(e4)
    print("바깥 except 블록2")
print("바깥 try-except 문 밖 ...")