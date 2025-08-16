import numpy as np

ROWS = 10
COLS = 5

def displayNselectMenu() :
    print("s : 예약현황 보기")
    print("r : 예약하기")
    print("c : 예약 취소")
    print("e : 프로그램 종료")

    item = input("\n원하는 메뉴 글자(s, r, c, e) 중 하나를 입력하세요 : ")

    return item

def showReservationStatus(a):
    print("\no가 에약 가능한 자리입니다.")
    for r in a:
        for c in r:
            if (c == 1): print("o", end=" ")
            else: print("x", end= " ")
            print()
        print()

def reserveSeat(a):
    row = int(input("원하는 좌석의 행(1 ~ " + str(ROWS) + ") 번호를 입력하세요. "))
    col = int(input("원하는 좌석의 열(1 ~ " + str(COLS) + ") 번호를 입력하세요. "))
    if (row >= 1 and row <= ROWS and col >= 1 and col <= COLS):
        if(a[row-1][col-1] == 1): a[row-1][col-1] = 0
        else: print("이미 예약되어 있는 자리입니다.")
    else: print("좌석 행 번호나 열 번호가 잘못되었습니다.")

def cancelReservation(a):
    row = int(input("원하는 좌석의 행(1 ~ " + str(ROWS) + ") 번호를 입력하세요. "))
    col = int(input("원하는 좌석의 열(1 ~ " + str(COLS) + ") 번호를 입력하세요. "))
    if (row >= 1 and row <= ROWS and col >= 1 and col <= COLS):
        if(a[row-1][col-1] == 1): a[row-1][col-1] = 0
        else: print("이미 예약되어 있는 자리입니다.")
    else: print("좌석 행 번호나 열 번호가 잘못되었습니다.")

seats = np.ones((ROWS, COLS))

while(True):
    menu = displayNselectMenu()
    if (menu == "s"): showReservationStatus(seats)
    elif(menu == "r"): reserveSeat(seats)
    elif(menu == "c"): cancelReservation(seats)
    elif(menu == "e"): print("시스템 종료되었습니다"); break