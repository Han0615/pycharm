import re

str = input("이름 : ")
m = re.match("^[가-힣]{2,4}$", str)
if (m == None):
    print("이름 형식에 맞지 않습니다")
    exit()

str = input("주소 : ")
m = re.match("^[가-힣]{2,4}도\\s+[가-힣]{2-4}시\\s+[가-힣]{2,6}로\\s+\\d{2,4}$", str)
if (m == None):
    print("주소 형식에 맞지 않습니다")
    exit()

str = input("우편번호 : ")
m = re.match("^\\d{5}", str)
if (m == None):
    print("우편번호 형식에 맞지 않습니다")
    exit()

str = input("핸드폰 번호 : ")
m = re.match("^01[01]-\\d{4}-\\d{4}$", str)
if (m == None):
    print("핸드폰 번호 형식에 맞지 않습니다")
    exit()

print("모든 자료를 형식에 맞게 입력하였습니다.")