p = input("두 정수를 입력하세요 : ")
p = p.split()

a = int(p[0])
b = int(p[1])
c = a/b # division-by-zero 예외 발생
print(c)


p = input("두 정수를 입력하세요 : ")
p = p.split()

try :
        a = int(p[0])
        b = int(p[1])
        c = a/b
except ZeroDivisionError:   # 예외 발생 시 except 절 실행
        c = -1

print(c)


try :
    x = 1 / 0
    y = 3 + n
    z = '3' + 1
except (ZeroDivisionError, NameError, TypeError) :  # 여러 개의 예외를 동일하게 처리하고 싶은 경우 except 절에 예외 타입들을 튜플 형태로 기술
    print("ZeroDivisionError, NameError, TypeError 중 하나 발생")


try :
    # try block
except :
    # catch block
except n :
    # catch block
else :              # 예외가 발생하지 않았을 경우에 실행되어야 하는 코드
    # else block
finally :           # 예외가 발생하든 그렇지 않든 실행되어야 할 코드
    # finally block
#11.2--------------------------------------
try :
    num 4/0
    print(num)
except ZeroDivisionError as e : # 예외 객체를 변수 e에 저장
    print(e)


try :
    f = open('test.txt')
    s = f.readline()
    i = int(s.strip())
except IOError as e :
    errno, strerror = e.args    # 예외 타입에 따라 전달되는 인수의 개수가 달라짐 -> 이를 파악하기 위해 오류 정보를 튜플 형태로 제공(에러 번호, 에러 메시지), 이로 인해 어떤 오류인지 구체적으로 파악 가능
    print("I/O error({0}): {1}".format(errno, strerror))
#11.3---------------------------------------------------------
import sys

try :
    f = open('test.txt')
    s = f.readline()
    i = int(s.strip())
except ZeroDivisionError as e :
    errno, strerror = e.args
    print("I/O error({0}): {1}".format(errno, strerror))
except NameError as e :
    print(e)
except :
    print("예기치 않은 오류 : ", sys.exc_info()[0])    # 여러 예외가 발생 가능한 경우, 구체적 예외는 앞에 기술하고 그 외의 예외에 대해서 동일하게 처리하고 싶은 경우 예외 타입을 생략한 except절을 사용
                                                    # , 예외에 대한 구체적 정보를 활용하고 싶다면 sys모듈의 exc_info() 함수 사용 (예외 타입, 예외 객체, 예외 내역 객체를 결과로 반환하는 함수)

def method1() :
    print("try 문 실행")
    raise ZeroDivisionError()   # raise() 통해 예외 발생 ( raise 예외타입 () )
try :
    method1()
except ZeroDivisionError as e :
    print("첫 번째 catch 문 실행" + str(e))
except Exception as e :
    print("두 번째 catch 문 실행" + str(e))
finally:
    print("finally block 실행")
#11.4------------------------------------------------------------------------
class NullNameException(Exception) :
    def __init__(self, desc, errno) :
        self.desc = desc
        self.errno = errno
    def __str__(self) :
        return "error number " + str(self.errno) + " : " + self.desc

try :
    raise NullNameException("사용자 정의 예외", 3)
except NullNameException as e :
    print(e)
    print(e.args)
#11.5---------------------------------------------------------------
try :
    f = open('test.txt', "r")
except FileNotFoundError :
    print("test.txt 파일 존재하지 않습니다")
#11.6--------------------------------------------------------------------
f = open("c:\\Temp\\test.txt")

BUF_SIZE = 10
buf = f.read(BUF_SIZE)      # 처음 buf에 10 사이즈만큼 읽어서 저장
while (buf != '') :
    print(buf)
    buf = f.read(BUF_SIZE)  # 읽고 난 후 다시 buf에 10사이즈만큼 읽어서 업데이트, 반복


f = open("c:\\Temp\\test.txt")

buf = f.readline()  # readline 메서드를 통해 파일에서 한 줄을 읽은 후 끝에 \n을 붙여 반환, 파일 끝이면 빈 문자열 반환

while (buf != '') :
    print(cnt, buf)
    buf = f.readline()


f = open("c:\\Temp\\test.txt")

for line in f:          # for문 활용해 한 줄씩 읽어 line에 저장, 출력 반복 -> readline() 자동화한 느낌, 더 효율적이고 단순한 방법
    print(line, end='')
    

lines = list(f) # 또는 lines = f.readlines() -> 한 번에 모든 라인 읽기


with open('test.txt') as f:
    read_data = f.read()    # with 블록이 끝나면 자동으로 close 메서드 호출
    
f.read()                    # 이후 read 문 실행하는 순간 닫힌 파일에 대해 작업하여 ValueError 예외 발생
#11.7-----------------------------------------------------------------
f = open("c:\\Temp\\test.txt", "w")
f.write("I love you")


v = ('I', 'love', 'you')
s = str(v)  # 문자열 외의 값을 저장할 경우 원하는 값을 문자열 형태로 변환하여 저장
f.write(s)


import os.path

if os.path.isfile("c:\\Temp\\test.txt"):
    print("파일이 이미 존재합니다")
else:
    f = open("c:\\Temp\\test.txt", "w")
    f.write("I love you")


from pathlib import Path

fname = Path("c:\\Temp\\test.txt")
if fname.is_file():
    print("파일이 이미 존재합니다.")
else :
    fname = str(fname.absolute())
    f = open(fname, "w")
    f.write("I love you")
#11.8--------------------------------------------------------
f = open("c:\\Temp\\test.txt")
ival = 135; f.write(ival)
rval = 135.67; f.write(rval)
cval = "123"; f.write(cval)
f.close()


import struct

f = open("c:\\Temp\\test.txt")
ival = 135; f.write(ival.to_bytes(1, byteorder='big'))  # int 객체의 to_bytes 메서드 사용하여 정수 -> 바이트 변환
rval = 135.67; f.write(struct.pack("f", rval))        # struct 모듈의 pack 함수를 통해 실수 -> 바이트 배열로 변환
cval = "123"; f.write(cval.encode())                          # str객체의 encode 메서드 사용하여 문자열 -> 바이트 배열로 변화
f.close()


import struct

f = open("c:\\Temp\\test.txt", "rb")    # 바이너리 모드로 읽기
ival = f.read(1); print(int.from_bytes(ival, byteorder='big'))  # int 클래스의 from_bytes 메서드 사용해 바이트 배열 -> 정수형
rval = f.read(4); print(struct.unpack("f", rval)[0])    # struct  모듈의 unpack 함수 사용해 바이트 배열 -> 실수형
cval = f.read(3); print(cval.decode())                          # 바이트 배열 객체의 decode 메서드 사용해 바이트 배열 -> 문자열
f.close()
#11.9--------------------------------------------------
import struct

f = open("c:\\Temp\\test.txt")
print(f.tell())                     # 파일 포인터가 0에서 시작해 read 메서드를 실행할 때마다 읽어 들인 바이트 수만큼 증가
ival = f.read(1); print(int.from_bytes(ival, byteorder='big'))
print(f.tell())
rval = f.read(4); print(struct.unpack("f", rval)[0])
print(f.tell())
cval = f.read(3); print(cval.decode())
print(f.tell())
f.close()


import struct

f = open("c:\\Temp\\test.txt")
print(f.tell())
f.seek(5, 0)
print(f.tell())
cval = f.read(3); print(cval.decode())
print(f.tell())

f.seek(1,0)
print(f.tell())
rval = f.read(4); print(struct.unpack("f", rval)[0])
print(f.tell())

f.seek(0,0)
print(f.tell())
ival = f.read(1); print(int.from_bytes(ival, byteorder='big'))
print(f.tell())

f.close()
#11.10-----------------------------------------------------------------
import locale
print(locale.getpreferredencoding())    # OS 시스템 전체의 인코딩 반환

f = open("c:\\Temp\\test.txt", "w")
print(f.encoding)                       # f 파일 객체 인코딩 반환


f = open("c:\\Temp\\test.txt", "w", encoding = "utf-8") # open 함수 encoding 키워드 매개변수를 사용하여 다른 인코딩 방식으로 오픈 가능
print(f.encoding)                                       # 인코딩 값 또한 바뀌어서 출력


print(sys.stdout.encoding)
print(sys.stdin.encoding)
#11.11---------------------------------------------------------------
import io
import struct

f = open("c:\\Temp\\test.txt", "wb")    # 파일을 쓰기 바이너리 모드(wb)로 열기
bw = io.BufferedWriter(f)               # f객체의 데이터를 바로 쓰지 않고 버퍼에 모았다가 사용하기
ival = 135; bw.write(ival.to_bytes(1, byteorder='big')) # 정수 135를 1바이트 바이너리로 변환, bw.write -> 버퍼에 해당 바이너리 데이터를 쓰기
bw.flush()                                                      # 버퍼에 모인 데이터를 즉시 파일에 기록
rval = 135.67; bw.write(struct.pack("f", rval))     # 실수 135.67을 4바이트 부동 소수점 바이너리로 변환
cval = "123"; bw.write(cval.encode())                       # 문자열 123을 UTF-8 바이트로 변환
f.close()


import io
import struct

f = open("c:\\Temp\\test.txt", "rb")        # 파일을 읽기 바이너리 모드(rb)로 열기
br = io.BufferedReader(f)
ival = br.read(1); print(int.from_bytes(ival, byteorder='big'))
rval = br.read(4); print(struct.unpack("f", rval)[0])
cval = br.read(3); print(cval.decode())
br.close()


import io
import struct

f = open("c:\\Temp\\test.txt", "wb")
bw = io.BufferedWriter(f)
ival = 135; bw.write(ival.to_bytes(1, byteorder='big'))
bw.flush()
rval = 135.67; bw.write(struct.pack("f", rval))
cval = "123"; bw.write(cval.encode())
bw.flush()      # bw.close() 저장 시 첫 번째 정수 값만 저장되고, 나머지 두 개의 값은 버퍼에 저장되어 있다가 꽉 차지 않은 상태에서 파일이 닫혀 저장되지 않아 오류 발생 -> flush 메서드를 사용하여 버퍼의 내용을 강제로 파일에 저장하거나 BufferedWriter 객체를 닫아줘야 다른 코드(밑에 버퍼 쓰기) 이어서 실행 가능
f.close()

f = open("c:\\Temp\\test.txt", "rb")
br = io.BufferedReader(f)
ival = br.read(1); print(int.from_bytes(ival, byteorder='big'))
rval = br.read(4); print(struct.unpack("f", rval)[0])
cval = br.read(3); print(cval.decode())
br.close()
br.close()


import io

output = io.BytesIO()   # 메모리에 바이너리 데이터를 저장할 빈 "노트" 생성
wrapper = io.TextIOWrapper(output, encoding='cp1252')   # 바이너리 노트를 텍스트로 읽고 쓰는 도구 설정(cp1252 인코딩)

ival = 135;
wrapper.write(str(ival)+"\n")   # 135를 문자열 "135"로 바꿔 줄바꿈(\n)과 함께 메모리에 저장
rval = 135.67;
wrapper.write(str(rval)+"\n")   # 135.67을 문자열 "135.67"로 바꿔 줄바꿈과 함께 저장
cval = "123"
wrapper.write(cval + "\n")  # "123"을 줄바꿈과 함께 저장

wrapper.seek(0,0)   # 메모리 노트의 읽기 위치를 맨 처음으로 이동
for line in wrapper.readlines():    # 메모리에서 모든 줄을 읽어 리스트로 가져오기
    print(line)     # 각 줄(135, 135.67, 123)을 출력


import io

output = io.StringIO()  # 메모리에 텍스트 데이터를 저장할 빈 "노트" 생성
ival = 135;
output.write(str(ival)+"\n")    # 135를 문자열 "135"로 바꿔 줄바꿈(\n)과 함께 메모리에 저장
print("I Love You!!", file=output)  # "I Love You!!"를 메모리 노트에 저장

contents = output.getvalue()    # 메모리 노트에 저장된 모든 텍스트 가져오기

print(contents)     # 저장된 텍스트("135\nI Love You!!\n") 출력
output.seek(0,0) # 메모리 노트의 읽기 위치를 맨 처음으로 이동
print("test " + output.readline())  # 첫 줄("135\n")을 읽고 "test "와 합쳐 출력
output.close()
#11.12---------------------------------------------------------------
os.rename("test1.txt", "test2.txt") # rename(src, dst) -> 파일명 src를 dst로 변경

os.remove("test2.txt") # remove(file_name) -> file_name 파일 삭제

os.mkdir("test") # mkdir(newdir) -> 디렉터리 newdir를 생성. 이미 존재할 경우는 FileExistsError 예외 발생

os.chdir("/home/newdir")    # chdir(newdir) -> 현 디렉터리를 newdir로 변경

os.getcwd() # getcwd() -> 현 작업 디렉터리 반환 

os.rmdir("/tmp/test")   # rmdir(dirname) -> 디렉터리 dirname을 삭제

for f in os.listdir("./"):  # listdir(path) -> path 경로 내에 파일이나 디렉터리 목록 반환. 경로가 주어지지 않으면 현 디렉터리를 의미
    
os.path.getsize("C:/Temp/test.txt") # path.getsize(fname) -> fname 파일의 크기를 바이트 단위로 반환

os.path.abspath("text.txt") # path.abspath(name) -> name 파일 또는 디렉터리의 절대 경로명 반환

os.path.basename("C:/Temp/test.txt") # path.basename(path) -> path 경로의 기본 이름(basename) 반환

os.path.dirname("C:/Temp/test.txt") # path.dirname(path) -> path 경로의 기본 이름을 제외한 경로를 반환

if os.path.exists("C:/Temp/test.txt"):  # path.exists(path) -> path 경로의 파일이나 디렉터리 존재 여부 반환
    
if os.path.isfile(f) == True:   # path.isfile(name) -> name이 파일인지 그렇지 않은지를 반환
    
if os.path.isdir(d) == True:    # path.isdir(name) -> name이 디렉터리인지 그렇지 않은지를 반환
    
os.path.getatime("C:/Temp/test.txt")    # path.getatime(path) -> path 경로의 파일이나 디렉터리의 최근 접근 시간을 1970년 1월 1일 기준 초단위로 반환. 파일이 없거나 권한이 없는 경우 os.error 예외 발생

os.path.getmtime("C:/Temp/test.txt")    # path.getmtime(path) -> path 경로의 파일이나 디렉터리의 최근 변경 시간으 1970년 1월 1일 기준 초 단위로 반환. 파일이 없거나 권한이 없는 경우 os.error 예외 발생

os.path.getctime("C:/Temp/test.txt")    # path.getctime(path) -> path 경로의 파일이나 디렉터리의 생성 시간을 1970년 1월 1일 기준 초 단위로 반환. 파일이 없거나 권한이 없는 경우 os.error 예외 발생


import os

if(os.path.isfile("system.ini")) :      # 파일 타입인지
    res = "파일"
elif (os.path.isdir("system.ini")) :    # 디렉터리 타입인지
    res = "디렉터리"
else : res = "존재하지 않음"

print(os.path.abspath("system.ini") + "은 " + res + "입니다.")  # 파일 객체의 경로명 파악하기 위해 abspath 함수 사용


import os

for f in os.listdir():  # os모듈의 listdir 함수 사용하여 디렉터리의 서브 디렉터리 및 파일 파악하기, 결과가 리스트 형태로 넘어오기 때문에 반복문을 사용하여 각 서브 디렉터리 및 파일에 대한 추가 정보 얻을 수 있음
    print("파일명" + f + "\t파일 크기: " + str(os.path.getsize(f)))    # 디렉터리 밑에 있는 파일이나 디렉터리의 크기 getsize 함수를 사용해 출력


import os, time

for f in os.listdir():  # 파일이나 디렉터리의 접근 시간, 생성 시간 및 수정 시간 파악하기 위해 path 모듈의 getatime, getctime, getmtime 함수 이용
    print("파일명" + f + "\t파일 크기: " + str(os.path.getsize(f)) + "\t 접근시간 : " + time.asctime(time.localtime(os.path.getctime(f)))) # time,localtime 함수로 초 값을 입력받아 로컬 타임으로 변환 -> time.asctime 함수를 적용해 일반적인 시간 형식으로 변환