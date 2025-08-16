d = 32.3
try :
    f = open("c:\\Temp\\test.txt","w")
    f.write("한글 ")
    f.write(str(d))
except FileNotFoundError as e:
    print(str(e))


f = open("c:\\Temp\\test.txt","w", encoding="UTF-16")   # 텍스트 모드로 파일 읽어 들일 때 저장 시의 인코딩 방식과 동일한 방식으로 읽어 들여야 함

try :
    f = open("c:\\Temp\\test.txt","r")  # UTF-16 방식으로 저장했으면 기본 인코딩 방식으로 오픈할 때 복호화할 수 없어 오류 발생
    s = f.read(3)
    d =  float(f.read(4))
    print(s, d)
except FileNotFoundError as e:
    print(str(e))

f = open("c:\\Temp\\test.txt","r", encoding="UTF-16")