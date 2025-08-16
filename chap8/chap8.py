str = "나는 너를 사랑한다"
str = '나는 너를 사랑한다'

str = '''나는 너를
        사랑한다 '''    # 여러 줄 표현할 경우 삼중 따옴표 사용
str = """나는 너를
        사랑한다"""

str1= "\b\b\b 나는\t너를\t사랑한다\n \b\b\b"
print(str1)
print("\377 \xff \xFF")     # 이스케이스 시퀀스, |(백슬래시) 형태로 16진수 표현
print("\\377 \xff \xFF")    # 이중 백슬래시는 문자열 그대로 출력
print(r"\377 \xff \xFF")    # 앞에 r(R) 붙이면 문자열 그대로 출력

#8.2------------------------------------------------------------------------------
str1 = "I love you."
str2 = "You love me."
print(str1 + " " + str2)

str2 = str1[6:]     # 대괄호 사용하여 인덱스와 함께 문자열 슬라이스
# 또는
str2 = str1[6:10]
print(str2)

str2 = str[0]
# 또는
str2 = str[0:1]
print(str2)

str1 = "나는 너를 사랑한다"
str2 = str1*2; print(str2)  # * 사용하여 문자열 반복

str1 = "나는 너를 사랑한다"
print("나" in str1); print("너를" in str1); print("너무" not in str1)    # 부분 문자열이 문자열에 포함되어 있는지 여부 검사 (in 연산자 not in 연산자)
#8.3---------------------------------------------------------------------------
str1[0] = "너"   # 오류
str1[3] = "나"   # 오류
print(str1)

str1 = "너" + str1[1:3] + "나" + str1[4:]
print(str1)
#8.4--------------------------------------------------
str1 = "나는 너를 사랑한다"
str2 = str1
str3 = "나는 너를 사랑한다"
if (str1 == str2) : print("내용 같음")
else: print("동일 문장")
if (str1 == str3) : print("내용 같음")
else : print("내용 다름")

str1 = "나는 너를 사랑한다"
str2 = "나는" + str1[2:]
if (str1 == str2) : print("내용 같음")  # 내용 같음
else: print("내용 다름")
if (str1 is str2) : print("동일 객체")
else : print("동일하지 않은 객체")        # 내용은 같지만 다른 객체

str3 = "나는 너를 사랑한다"
if(str1 is str3) : print("동일 객체")   # 동일 객체
else: print("동일하지 않은 객체")
#8.5------------------------------------------------------
str1 = "나는 너를 사랑한다"
print(str1.startswith("나")) # 문자열이 "나" 로 시작하는지 검사
print(str1.endswith("다"))   # 문자열이 "다" 로 끝나는지 검사
print(str1.startswith("너", 3))  # 3번째 인덱스부터 "너"로 시작되는지 검사
print(str1.endswith("다", 5))    # 5번째 인덱스부터 "다"로 끝나는지 검사

str1 = "abcisabsisabc"
print(str1.find("abc")) # 처음 "abc"가 나온 인덱스 찾기
print(str1.find('i'))   # 처음 'i'가 나온 인덱스 찾기
print(str1.find('i', 4))    # 4번째 인덱스부터 처음 'i' 나온 인덱스 찾기
print(str1.rfind("abc"))    # 마지막 "abc"가 나온 인덱스 찾기
print(str1.rfind('s'))  # 마지막 's'가 나온 인덱스 찾기
print(str1.rfind('s', 0, 8))    # 0번째 인덱스부터 8번째 인덱스까지 마지막으로 's' 나온 인덱스 찾기
#8.6---------------------------------------------------------------
seperator = "+++"
seq = ("I love you.", "You love me.", "!!!")
str3 = seperator.join(seq); print(str3) # join 메서드 이용해 분리자 중심으로 연결하기

str1 = "i love you."
str1 = str1.capitalize()    # capitalize 메서드 이용해 문자열의 첫 글자 대문자로 바꾸기
str2 = str1 + "you love me.".capitalize()
print(str2)
print(str2.title())     # title 메서드 이용해 문자열 내의 모든 단어 첫글자 대문자로 바꾸기

str1 = "선택 메뉴"
str1 = str1.rjust(len(str1) + 1, "*"); print(str1)  # rjust 메서드 사용해 문자열 오른쪽에 특정 문자 추가
str1 = str1.ljust(str1.__len__() + 1, "+"); print(str1) # ljust 메서드 사용해 문자열 왼쪽에 특정 문자 추가
str1 = str1.center(len(str1) + 4, "="); print(str1) # center 메서드 사용해 문자열 앞뒤로 특정 문가 추가
str2 = "34"; str2 = str2.zfill(8); print(str2)  # zfill 메서드 사용해 문자열 앞을 0으로 채우기
str3 = "3456"; str3 = str3.zfill(8); print(str3)

str1 = "i love you. you love me."
str1 = str1.replace('you', 'You')   # replace 메서드 사용해 문자열 일부분 치환하기 (모든 'you'를 'You' 로 치환)
str1 = str1.replace('you', 'You', 1)    # count 옵션 사용해 개수 지정
print(str1)

str1 = "나는 너를 사랑한다. 너는 나를 사랑한다."
source_chars = "나너사랑"
dest_chars = "너나싫어"
table = str1.maketrans(source_chars, dest_chars)    # maketrans 메서드 사용해 문자열에서 문자 단위로 매핑 테이블 생성 (두 문자열 길이는 같아야 하며, 각각 대응하는 문자로 매핑)
print(str1.translate(table))    # translate 메서드 사용해 주어진 매핑 테이블을 사용해 문자열의 각 문자 대체

str1 = "I love you. You love me."
str1 = str1.swapcase(); print(str1) # swapcase 메서드 사용해 대소문자 변환
str1 = str1.upper(); print(str1)    # upper 메서드 사용해 대문자로 변환
str1 = str1.lower(); print(str1)    # lower 메서드 사용해 소문자로 변환

str1 = " this is a test ***  "; print(str1, len(str1))
str1 = str1.lstrip(); print(str1, len(str1))    # lstrip 메서드 사용해 앞 공백만 제거
str1 = str1.rstrip(); print(str1, len(str1))    # rstrip 메서드 사용해 뒤 공백만 제거
str1 = " this is a test ***  "
str1 = str1.strip(); print(str1, len(str1))     # strip 메서드 사용해 앞, 뒤 공백 제거

str1 = "I\tlove\tyou.\tYou\tlove\tme."  # 탭문자('\t') 일정 크기의 공백 문자 출력
print(str1)
print(str1.expandtabs(5))   # expandtabs 메서드 사용해 탭문자에 대응되는 탭의 크기 지정
print(str1.expandtabs())

str1 = "I love you. You love me."
print(str1.count("love"))   # count 메서드 사용해 부분 문자열이 몇 번 나오는지 확인
print(max(str1))    # max 메서드 사용해 문자열 내의 가장 큰(유니코드 기준) 알파벳 문자 확인
print(min(str1))    # min 메서드 사용해 문자열 내의 가장 작은(유니코드 기준) 알파벳 문자 확인
#8.7-----------------------------------------------------------------------
instr = "minus one      two,three:four.five"
words = instr.split()   # split 메서드 사용하여 분리 문자 기준으로 문자열 분리, 인수가 주어지지 않았으므로 공백을 기준으로 분리
for w in words: print("-" + w + "-")    # 공백 문자 기준으로 분리된 문자열 앞 뒤로 "-" 추가
print("")
words = instr.split(".")    # . 기준으로 분리
for w in words: print("-" + w + "-")

import re
instr = "minus one      two,three:four.five"
words = re.split(r"[ ,.:]+", instr) # re 모듈의 split 메서드 사용해 여러 분리 기준 문자로 분리
for w in words: print("-" + w + "-")

instr = "나는 너를 사랑한다.\n너도 나 사랑하지?\n안 그러니?"
lines = instr.splitlines()  # 문자열이 여러 라인들로 구성된 경우, splitlines 메서드 사용해 라인별로 분리
for l in lines: print(l)
#8.8---------------------------------------------------------------------------
c = "\u56db"; print(c); print(c.isdecimal(), c.isdigit(), c.isnumeric())
c = "\u2460"; print(c); print(c.isdecimal(), c.isdigit(), c.isnumeric())
c = "\u2174"; print(c); print(c.isdecimal(), c.isdigit(), c.isnumeric())
c = "\u2155"; print(c); print(c.isdecimal(), c.isdigit(), c.isnumeric())
c = "\u00B2"; print(c); print( c.isdecimal(), c.isdigit(), c.isnumeric())
#8.9----------------------------------------------
str = "나는 너를 사랑한다"
print(str)
str2 = str2.encode()
print(str2)
str2 = str.encode("UTF-16")
print(str2)

str = "I Love You!!!"
str2 = str.encode("ASCII")
print(str2)

str = "나는 너를 사랑한다."
str2 = str.encode("ASCII")  # 한글 문자열은 ASCII 인코딩 방식으로 변환시 오류 발생
print(str2)

str = "really 나는 너를 사랑한다 !!!"
str2 = str.encode("ASCII", "ignore"); print(str2)
str2 = str.encode("ASCII", "replace"); print(str2)
str2 = str.encode("ASCII", "xmlcharrefreplace"); print(str2)
str2 = str.encode("ASCII", "backslashreplace"); print(str2)
str2 = str.encode("ASCII", "namereplace"); print(str2)
#8.10---------------------------------------------------------
#8.11----------------------------------------------------------------
import re

str = "I have a cat, but I like my dog better!"
pattern = r".*(cat|rabbit).*"   # cat 또는 rabbit 문자열을 찾는 패턴, 앞 뒤 어떤 문자가 와도 상관 없음 -> 매칭 성공
m = re.match(pattern, str); print(m)
pattern = r".*rabbit.*"         # rabbit 문자열 찾는 패턴, 앞 뒤 어떤 문자가 와도 상관 없음 -> 매칭 실패
m = re.match(pattern, str); print(m)
pattern = "\\d[0-35-9]-\\d\\d-\\d\\d"   # 숫자1개 + 숫자 0~3, 5~9 중 1개- 숫자 1개 + 숫자 1개 - 숫자 1개 + 숫자 1개 문자열 찾는 패턴
str = "32-14-78"
m = re.match(pattern, str); print(m)
str = "34-14-78"
m = re.match(pattern, str); print(m)


import re

str = "cat, but I like my dog better!"
pattern = r"(\w+),\s+(\w+)" # [단어,(공백) 단어] 문자열 찾는 패턴
m = re.match(pattern, str); print(m.string[m.start(): m.end()])


import re

str = "cat, but I like my dog better!"
pattern = r"(\w+),\s+(\w+)"
m = re.match(pattern, str)
print(m.string[m.start(): m.end()])
print(m.string[m.start(1):m.end(1)]) # 첫 번째 그룹의 첫 인덱스부터, 첫 번째 그룹의 끝 인덱스까지 -> cat
print(m.string[m.start(2):m.end(2)]) # 두 번째 그룹의 첫 인덱스부터, 두 번째 그룹의 끝 인덱스까지 -> but


import re

str = 'fool1\nFoo2'
pattern = r"foo.*$"     # foo 로 시작하고(foo) 뒤에 어떤 단어가 오든 상관없고(.*), 한 라인에서 끝나는($) 패턴
m = re.match(pattern, str)
print(m.string[m.start(): m.end()])     # 매칭 실패했기 때문에 m이 None이 되었기 때문에 string,start(),end() 접근 불가 -> 오류 발생

import re

str = 'fool1\nFoo2'
pattern = r"foo.*$"
m = re.match(pattern, str, re.S)    # 패턴에서 .(점) 이 뉴라인 문자 즉, 줄 바꿈까지 포함하도록 만들어주는 옵션 re.S 추가
print(m.string[m.start(): m.end()])

import re

str = 'Foo1\nFoo2'
pattern = r"foo1.*$"
m = re.match(pattern, str, re.S|re.I)   # re.I 플래그를 지정해 대소문자 구별하지 않는 옵션 설정, 이미 있던 re.S 플래그와 함께 사용해야 하므로 비트 OR로 결합
print(m.string[m.start(): m.end()])


import re

str = "i love you"
print(re.match("v", str))   # None
print(re.search("v", str))
print(re.match("i", str))
print(re.search("i", str))
print(re.search("^i", str)) # 문자열 시작이 i 인지 확인 -> "^" 추가해 search 함수로 match 함수 구현 가능


import re

str = "i love you"
print(re.match("i", str))
print(re.fullmatch("i", str))   # None
print(re.fullmatch(r"i.+", str))    # 패턴을 전체 문자열과 일치하도록 확장


import re
str = "i love you"
mlist = re.findall("\w+", str)
for e in mlist:
    print(e)


import re

instr = "minus one      two,three:four.five"
words = re.split(r"[ ,.:]+", instr)
for w in words: print(w)


input = "i      like    you"
str = re.sub(r'like', '', input); print(str)    # like 공백으로 치환
str = re.sub(r'like', 'love', input); print(str)    # like 를 love로 치환
str = re.sub(r'\s+', r'', input); print(str)    # 공백 제거
#8.12--------------------------------------------------------------------------
import re

regExp = "01[078]-\\d{4}-\\d{4}"

str = "010-5182-0173"
print(re.match(regExp, str))    # re.match()에 직접 문자열 패턴을 전달, 함수 호출마다 패턴을 새로 컴파일 -> 반복 사용 시 비효율적

str = "013-5182-0173"
print(re.match(regExp, str))    # None, 세 번째 숫자 0 또는 7 또는 8 이 아님

str = "013-518-0173"
print(re.match(regExp, str))    # None, 자릿수 다름


import re

regExp = re.compile("01[078]-\\d{4}-\\d{4}")    #

str = "010-5182-0173"
print(regExp.match(str))    # re.compile()로 패턴을 미리 컴파일해 객체로 저장, 컴파일된 객체를 재사용해 매칭 -> 반복 사용 시 효율적

str = "013-5182-0173"
print(regExp.match(str))    # 결과는 동일

str = "013-518-0173"
print(regExp.match(str))    # 결과는 동일