from random import gauss

print("안녕하세요, #Python") #화면에 출력하는 문장
#-----------------------------------------------------
print("1", end='') #end 속성을 이용해 줄 바꾸지 않고 출력
print("2", end='')
print("3")

print("4", end='\n') #end 값을 줄을 바꾸는 특수 문자인 '\n' 으로 설정
print("5", end='\n')
print("6")

print("A" "1" "ㄱ") # 공백으로 분리 (문자열만 사용 가능, 출력 값 사이 공백 제거)
print("A", 1, "ㄱ") # 콤마(,)로 분리 (숫자 값도 사용 가능, 출력 값 사이 공백 하나)
print("A" + str(1) + "ㄱ") # '+'기호로 분리(문자열만 사용 가능, 숫자를 문자열로 변환)

name = "John"
print("Hello, %s!" % name)  # %S : 문자열 형태의 출력
                            # %d : 정수형 출력
                            # %f : 부동 소수점 형식 출력
                            # %.nf : 부동 소수점을 소수점 이하 n자리까지 출력 ... 등

name = "John"
age = 23
print("%s은 %d살입니다." % (name, age))
#----------------------------------------------------------------------------
x = input("수식을 입력하시오 : ") # 사용자가 입력한 수식 그대로 출력
print(x)
y = eval(input("수식을 입력하시오 : "))
print(y)

x = eval(input("수식을 입력하시오 : ")); print(x) # 한 줄에 여러 문장 표현 해야 할 경우 앞 문장 끝에 ';' 붙임

print("Statements in Python typically end with a new line." + \
      str(x) + \
      "this is a test for multi-line statements.") # 연속 문자 '\' 사용 하여 한 문장에 여러 라인 표현

x = 3      # 변수에 임의 유형의 값 저장 가능
print(x)
x = "abc"
print(x)
#--------------------------------------------------------------------------
w = 'test'
x = "test"
y = '''test'''
z = """test"""

p = """this is a paragraph. It is
made up of multiple lines and sentences.""" # 3중 따옴표를 사용하면 여러 줄에 걸쳐 문자열 표현 가능

str = 'This is a test'
print(str)          # 전체 문자열 출력
print(str[0])       # 첫 글자 출력
print(str[2:5])     # 3번째에서 6번째까지의 부분 문자열 출력
print(str[2:])      # 3번째 글자부터 끝까지 출력
print(str *2)       # 전체 문자열을 두 번 출력
print(str + "!!!")  # 합쳐진 문자열 출력

list = [1, 2.3, "a"]
print(list)
print(list[0])
print(list[0:0])
print(list[1:])
print(list[1:-2])    # list[1:1]과 동일
print(list *2)
print(list + ['c', 'd'])
print(list[-1])

print(list[4])       # 인덱스 범위 초과 오류
print(list[4:6])     # 부분 리스트를 지칭하는 경우는 오류 없이 빈 리스트 반환

list = [1, 2.3, "a"] # 리스트의 특정 원소 내용 바꾸거나, 리스트의 일부를 다흔 리스트로 변경 가능
list[0] = 3
print(list)
list[0:2] = [2,4]
print(list)
list[0:2] = [[3,4]]
print(list)
#------------------------------------------------------------------------------
tuple = (1, 2.3, "a")
print(tuple)
print(tuple[0])
print(tuple[0:0])
print(tuple[1:])
print(tuple[1:-2]) # tuple[1:1]과 동일
print(tuple *2)
print(tuple + ('c', 'd'))
print(tuple[-1])
tuple[0] = 4       # 내용 변경 시 오류 발생
#----------------------------------------------------------------------------------
dict = {1:'kim', 2:'lee', 'three':'ko'}
dict[4] = 'bae'      # 새로운 항목을 추가할 경우 새로운 키를 이용하여 값 지정
print(dict)          # 항목이 추가 될 경우 어느 위치에 추가될지 알 수 없다

print(dict[4])       # 딕셔너리에서는 항목들 사이에 순서가 없다고 생각, 따라서 항목을 접근할 경우 인덱스가 아닌 지정된 키를 이용하여 접근
print(dict['three'])

print(dict.keys())   # dict클래스의 keys() 메서드를 통해 키 얻기
print(dict.values()) #  dict 클래스의 values() 메서드를 통해 값 얻기
#-------------------------------------------------------------------------------------
x       # 오류
x = 10  # <- 초기화 해야 함

a=10
b=5
#a + 1 = b  # 오류

a = a+1    # a 위치의 값에 1을 더한 값을 a 위치에 저장

a = b = 4;
a, b, c = 1, 1.1, '1'
#-----------------------------------------------------------------------------------------------
print([1,2,3] + (2,3))  # 리스트 값과 튜플 값 합치기 -> 튜플 값 리스트 형태로 변환 필요

print([1,2,3] + list((2,3)))
#----------------------------------------------------------------------------------------------
8/3   #2.6666666
8//3  #2

8%3   #2
3%5   #3
#------------------------------------------------------------------------------------------------
import random

print(random.random())                                          # random(), 0 <= x < 1.0 사이의 임의의 실수 값
print(random.uniform(1,2))                                # uniform(a,b), 균일 분포에 따른 a <= x < b 사이의 임의의 실수 값
print(random.gauss(0,3))                              # gauss(mu, sigma), 평균 mu와 표준편차 sigma의 정규분포에 따른 임의의 실수 값
print(random.randrange(1,10))                         # randrange(a,b), 내장 함수 range(a,b)의 값 중에서 임의의 값
print(random.choice('a','b','c','d'))                       # choice(seq), seq 데이터 중에서 임의의 값
seq = ['a','b','c','d']; print(random.shuffle(seq)); print(seq) # shuffle(seq), seq 데이터를 무작위로 섞음
print(random.sample(['a','b','c','d'],2))           # sample(seq,k), seq 데이터로부터 k 개수만큼 무작위로 선택
#-----------------------------------------------------------------------------------------------------
x = 2 ** (0.5); print(x)
x = 2 ** 8; print(x)
#-----------------------------------------------------------------------------------
is_fat = True
state = "뚱뚱" if is_fat else "홀쭉"     # is_fat -> true일 경우 "뚱뚱", false일 경우 "홀쭉" 출력
print(state)

val = int(input("값 ?"))
absVal = val if val > 0 else -val       # 입력한 val 양수일 경우 val 출력, 음수일 경우 -val 출력
print(absVal)
#----------------------------------------------------------------------------------
a = 20; b = 10; c = b + 10; z = a is c; print(z) # True
a = 2.5; b = 2.5; z = a is b; print(z) # True
a = 2.5; b = 2; c = b + 0.5; z = a is c; print(z) # False -> 정수 값인 경우는 게산에 의해 나온 값도 동일 정수 객체를 지시하는데, 실수형 객체인 경우는 그렇지 않음
#---------------------------------------------------------------------------------
n = 3
if ((n % 2) == 1) :
      print("홀수입니다")

n = 3
if ((n % 2) == 1) : print("홀수입니다"); n = n + 1
#------------------------------------------------------------------------
if age >= 40 and height >= 170 :
      print("자격이 됩니다")
else :
      print("자격이 안 됩니다")

if age >= 40 :
      if height >= 170 :
            print("자격이 됩니다")
      else:
            print("자격이 안 됩니다")
else :
      print("자격이 안 됩니다")
#-----------------------------------------------------------------
if (score >= 90) : print("A 학점 입니다")
elif (score < 90 && score >= 80) : print("B 학점")
elif (score < 80 && score >= 70) : print("C 학점")
elif (score < 70 && score >= 60) : print("D 학점")
else : print("F 학점")
#------------------------------------------------------------------------------
print("안녕하세요.")
print("안녕하세요.")
print("안녕하세요.")
print("안녕하세요.")
print("안녕하세요.")

cnt = 1 # 반복 변수 초기 값
while (cnt <= 5) :
      print("안녕하세요.")
      cnt += 1

cnt = 0  # 보통 카운트 초기 값 0으로 설정
while (cnt < 5):
      print("안녕하세요.")
      cnt += 1

i = 1
while (i <= 5) :
      print(str(i) + " " + str(i*10) + " " + str(i*100))
      i = i + 1

cont = 'y'
while (cont == 'y') :
      print("반복 작업 내용")
      cont = input("계속하시겠습니까 ? ('y' or 'n') ")
#-----------------------------------------------------
t = (1,2,3,4,5)
sum = 0
for var in t :
      sum += var
print(sum)

str = "i love you"
cnt = 0
for c in str :
      if c == 'o' : cnt += 1
print(cnt)

t = (1,2,3,4,5)
sum = 0
for idx in range(len(t)) :
      sum += t[idx]
print(sum)

cnt = 1
while cnt <= 5 :
      print("안녕하세요")
      cnt += 1

for idx in range(5) :
      print("안녕하세요")

n = int(input("n의 값을 입력하시오"))
sum = 0;
for i in range(1, n+1) :
      sum = sum + i;
print("1 ~ " + str(n) + "까지의 합은 " + str(sum) +  "입니다.")

n = int(input("n의 값을 입력하시오"))
sum = 0;
for i in range(n, 0, -1) :
      sum = sum + i;
print( str(n) + "에서 " + "1까지의 합은 " + str(sum) + "입니다.")

sum = 0;
for i in range(3, 100, 3) :
      sum = sum + i;
print("1에서 100까지의 3의 배수의 합은 " + str(sum) + "입니다.")
#-----------------------------------------------------------
for r in range(0, 10) :
      if r == 3 : break

i = 1
while (i < 5) :
      print("hoho")
      i += 1
else : print("now")

i = 1
while (i < 5) :
      print("hoho")
      if (i==2) : break      # while 문은 반복이 완전히 끝나지 않고 중간에 break문에 의해 빠져 나올 경우 반복 조건이 만족되어 else 문 실행되지 않음
      i += 1
else : print("now")

list = ["김", "이", "박", "오", "최"]
for name in list :
      print(name)
      #if name == "박" : break
else : print("정상적으로 수행되었음")   # break 문 으로 빠져 나올 경우 마찬가지로 else 문 실행되지 않음
#------------------------------------------------------------------------
sum = 0
for i in range(1, 101) :
      if (i % 2) == 0 : continue    # continue 앞에는 조건문이 와야하고, 해당 조건문이 참일 경우 continue(건너뛰고) 다음 반복 진행
      sum += i;
print("홀수의 합" + str(sum))
#-------------------------------------------------------------
if (n % 2) == 0 : print("짝수입니다")

if (n % 2) == 0 : print("짝수입니다")
else : pass

n = 1;
while n < 10 :
      if n % 2 == 1 : n += 1; continue    # continue 문이 실행 될 경우 continue 밑에 있는 실행 코드 건너뜀

      print(n)
      n += 1

n = 1;
while n < 10 :
      if n % 2 == 1 : n += 1; pass    # pass 문이 실행 될 경우 홀수든 짝수든 pass문 밑에 코드 실행

      print(n)
      n += 1
#--------------------------------------------------------------------------
for i in range(0, 5) :
      for c in range(0, 7) :
            print("*", end="")      # end는 print() 함수 옵션으로, 출력 끝에 추가할 문자를 지정. 기본값은 end="\n"(줄바꿈), 현재는 빈 문자열을 넣어, 출력 후 줄바꿈 안 함
      print()

for r in range(0, 5) :
      for c in range(0, r+1) :
            print("*", end="")
      print()

for dan in range(2, 10) :
      print(str(dan) + "단")
      for idx in range(1, 10) :
            print(str(dan) + " * " + str(idx) + " = " + str(dan*idx))
      print()
#------------------------------------------------------------------------------------------
def add(a,b):
      "두 수를 받아들여 합을 구하는 프로그램"
      c = a + b
      return c

s = add(3, 7)
print(s)

def maxmin(x,y) :
      if (x > y) : return (x, y)
      else : return (y, x)

data1 = 7
data2 = 5
max, min = maxmin(data1,data2)
print("최대 : " + str(max) + " 최소 : " + str(min))
#----------------------------------------------------------------------------
def changeList(list) :
      "넘어온 리스트에 새로운 항목을 추가함"
      list.append('d')
      return

mylist = ['a', 'b', 'c']
changeList(mylist)            # changeList 함수의 변수 list에 mylist가 복사되어 리스트 a, b, c에 d가 추가되어 출력
print(mylist)


def changeValue(val) :
      "넘어온 값을 하나 증가시킴"
      val = val + 1
      return val

a = 3
changeValue(a)          # 숫자 객체는 변경 불가능한 객체이므로 a는 그대로 3을 가리키고 changevalue 함수 안에 val 변수만 a가 가리키는 3에 1을 더한 4를 가리킨다
print(a)

a = changeValue(a)      # changeValue 로 증가된 값을 다시 a변수에 저장하면 3이 아닌 4로 출력
print(a)
#--------------------------------------------------------
def increment(x) :
      "인수보다 하나 증가시킨 값을 반환"
      x = x + 1
      return x

a = 10
a = increment()   # 매개변수의 수보다 적은 수의 값을 넘겨줌 -> 오류 발생
print(a)


def gap(first, second) :
      "두 수의 차이, 즉 first - second를 반환"
      diff = first - second
      return diff

diff = gap(7, 3)
print(diff)
diff = gap(second=3, first=7)
print(diff)
#------------------------------------------------------------
def printUser(name, age = 18) :     # (age = 18, name) -> 이런식으로 디폴트 매개변수 뒤에 일반 매개변수가 정의되면 오류 발생
      "이름과 나이를 화면에 출력"
      print("이름 : " + name)
      print("나이 : " + str(age))
      return
printUser("이순신", 55)
printUser("홍길동")

def printUser(name="익명", age = 18) :
      "이름과 나이를 화면에 출력"
      print("이름 : " + name)
      print("나이 : " + str(age))
      return
printUser()
printUser("김병만")
printUser("김병만", 55)
printUser(55)     # 매개변수 순서 차례대로 대응하기 때문에 뒤 쪽 매개변수의 값만 넘겨주려면 키워드 인자 사용
printUser(age = 55)     # 키워드 인자 사용하여 뒤에 있는 매개변수만 변경
#-----------------------------------------------------------
def printMe(arg1, *others) :
      "최소한 하나의 인수를 받아들여 출력"
      print(arg1, end="")
      for arg in others :
            print(arg, end="")
      print()
      return
printMe(1)
printMe(1,2)
printMe(1,2,3)
printMe(1,2,3,4,5,6)

def printMe(*others, arg1) :  # 가변 개수 매개변수 순서바꾸기 가능
      "최소한 하나의 인수를 받아들여 출력"
      print(arg1, end="")
      for arg in others :
            print(arg, end="")
      print()
      return
printMe(1,2,3,4,5, arg1=6) # 가변 개수 매개변수가 앞에 온다면 키워드 인자 사용하여 필수 인자는 따로 지정을 해줘야 함

def print_args(*args):
      for cnt, val in enumerate(args) :   # enumerate 함수를 이용해 각 매개변수의 인덱스와 값 쌍을 얻을 수 있음
            print( '{0}. {1}'.format(cnt, val) )
print_args('야옹이', '멍멍이', '누렁이')

def print_keyword_args(**kwargs) :
      for keyword, value in kwargs.items() :
            print( '{0} = {1}'.format(keyword, value) )
print_keyword_args(cow = '누렁이', dog = '멍멍이', cat = '야옹이')
#-----------------------------------------------------------
def add(num1, num2) :
      "두 개의 수를 받아들여 그 합을 반환"
      res = num1 + num2
      return res
def add(num1, num2, num3) :
      "세 개의 수를 받아들여 그 합을 반환"
      res = num1 + num2 + num3
      return res

x = add(3,5)      # 뒤에 정의한 인자의 개수가 3개인 add 함수가 덮어씌어져 인자 개수 부족으로 오류 발생
print(x)
y = add(3,5,7)
print(y)
#----------------------------------------------------------------------
def sum(n) :
      if (n==1) : return 1
      else : return sum(n-1) + n    # ex) sum(4)를 구한다면 sum(4) = sum(3) + 4, sum(3) = sum(2) + 3, sum(2) = sum(1) + 1, sum(1) = 1 이런식으로 큰 문제를 작은 하위문제로 나누어 해결
#------------------------------------------------------------
total = 0   # 전역변수 선언
def add(arg1, arg2) :
      print("Inside the function local total : ", total)
      return arg1 + arg2
total = add(10,20)
print("Outside the function global total : ", total) # 전역변수 접근 가능

def add(arg1, arg2) :
      total = arg1 + arg2     # 지역변수 선언
      print("Inside the function local total : ", total)
      return total
add(10,20)
print("Outside the function global total : ", total)  # 지역변수 접근 불가

total = 0   # 전역변수 선언
def add(arg1, arg2) :
      total = arg1 + arg2     # 지역변수 선언
      print("Inside the function local total : ", total)
      return total
add(10,20)
print("Outside the function global total : ", total)  # 전역변수 접근 가능, 지역변수 접근 불가 -> 전역변수 total인 0이 출력

total = 0   # 전역변수 선언
def add(arg1, arg2) :
      global total      # global 이용해 total을 전역변수로 처리
      total = arg1 + arg2     # 지역(global)변수 선언
      print("Inside the function local total : ", total)
      return total
add(10,20)
print("Outside the function global total : ", total)  # 전역변수 접근 가능, 지역(global)변수 접근 가능 -> 지역변수 total인 30 출력
#------------------------------------------------
def add(arg1, arg2) :
      total = arg1 + arg2
      print("Inside the function local total : ", total)
      return total
f = add     # 변수에 함수명을 저장
sum = f(10,20)    # 함수 호출, f = add print(f(10,20)) 이렇게 사용해도 되지만 나중에 편리하게 함수를 변수처럼 사용하기 위해 재선언하는 느낌?
print("Outside the function global total : ", sum)

def add(arg1, arg2) : return arg1 + arg2
def substract(arg1, arg2) : return arg1 - arg2
def multiply(arg1, arg2) : return arg1 * arg2
def divide(arg1, arg2) : return arg1 / arg2

def apply(x, y, func) : return func(x, y) # 함수를 변수처럼 인자로 이용

for f in(add, substract, multiply, divide) :
      print(apply(5, 3, f))
#---------------------------------------------------------------------
def add(v1, v2) : return v1 + v2    # 일반 함수
add2 = lambda v1, v2 : v1 + v2      # 익명 함수

def makeIncrementor(n) : return lambda x : x + n  # lambda를 이용해 함수를 만드는 함수 정의

f = makeIncrementor(1)  # makeIncrementor함수를 이용해 1을 더하는 함수로 호출
newval = f(5)
print(newval)

g = makeIncrementor(2)  # makeIncrementor함수를 이용해 2를 더하는 함수로 호출
newval = g(5)
print(newval)

y = (lambda x : x + 5) (34)   # lambda 함수 이용해서 한줄로 함수를 변수에 저장한 후 함수명처럼 사용
print(y)

y = makeIncrementor(5) (34)
print(y)

def makeIncrementor(n):
    def incrementor(x):  # 내부 함수만 이용해서 만들 수 있지만 lambda를 이용하면 한줄에 간결하게 만들 수 있음
        return x + n
    return incrementor

f = makeIncrementor(1)
newval = f(5)
print(newval)  # 6
g = makeIncrementor(2)
newval = g(5)
print(newval)  # 7


def f(x) : return (x % 2) == 0      # def f로 함수 정의 후 filter에 사용. 재사용 가능
print(list(filter(f, range(-5, 5))))

print(list(filter(lambda x : (x % 2) == 0, range(-5,5))))   # lambda로 즉석에서 함수 만들어 사용. 한 번 쓰고 끝

example = [1,2,3,4,5,6]
print(list(map(lambda x: x * x, example)))

from functools import reduce

f = lambda x, y : x + y
print(reduce(f, example))
#------------------------------------------------------------------------------
def outer(n1) :
      def inner(n1) :
            return n1 + 1
      n2 = inner(n1)
      print(n1, n2)

y = outer(5)
x = inner(3)      # 중첩 함수 또는 내부 함수는 바깥 함수만을 통해 접근 가능 -> 오류 발생

def square(val) :
      def innerSquare(x):
            return x * x
      if isinstance(val, str):      # 문자열이라면 숫자형으로 변환
            return innerSquare(int(val))
      else: return innerSquare(val)

print(square(3))
print(square('3'))      # 중첩 함수를 이용해 문자열이든 숫자형이든 같은 결과가 나오도록 함수 정의

def square(num):
      return num ** 2
def sphere(num):
      return num ** 3
print(square(5))
print(sphere(5))

def pow_factory(p):
      def pow(n):
            return n**p
      return pow
powerOfTwo = pow_factory(2)   # pow_factory 함수를 이용해 동적으로 인자를 받아 제곱하는 함수 생성
powerOfThree = pow_factory(3) # pow_factory 함수를 이용해 동적으로 인자를 받아 세제곱하는 함수 생성
print(powerOfTwo(5))
print(powerOfThree(5))


def f() :
      print(x)    # 3
x = 3 # 전역 변수 선언
f()
print(x)    # 3


def f():
      x = 45      # 지역 변수 선언
      print(x)    # 45
x = 3 #전역 변수 선언
f()
print(x)    #3


def f():
      global x    # 지역변수(global) 선언 -> 전역변수 처리
      x = 45
      print(x)
x = 3
f()
print(x)


def f():
      x = 45
      def g():
            x = 145
            print(x)
      g()
      print(x)
x = 3
f()
print(x)


def f():
      x = 45
      def g():
            nonlocal x # 지역 변수로 처리되지 않아 f() 함수 안에 있는 x도 145로 바뀜, nonlocal은 중첩 함수 내에서만 선언 가능하며, 바깥 함수에서는 사용할 수 없음
            x = 145
            print(x)
      g()
      print(x)
x = 3
f()
print(x)
#---------------------------------------------------------------------------
def my_message(msg):
      print("bmkim 메시지" + msg)

def repeat2(func) :
      def wrapper(msg) :
            func(msg)
            func(msg)
      return wrapper

new_func = repeat2(my_message)      # 확장 함수를 사용할 때는 원함수를 인수로 함수 생성함수를 호출, 그 결과를 변수에 저장한 후 이 변수를 이용해 호출
new_func("I love you")


def repeat2(func) :
      def wrapper(msg) :
            func(msg)
            func(msg)
      return wrapper

@repeat2
def my_message(msg) :
      print("bmkim 메시지 " + msg)
# =
# def my_message(msg):
#     print("bmkim 메시지 + msg)
# my message+ repeat2(my_message)

my_message("I love you")


@reverse
@repeat2
def my_message(msg) :
      print("bmkim 메시지 : " + msg)   # 데코레이터의 순서에 따라 결과가 달라질 수 있음. 주의
# =
# my_message = reverse(repeat2(my_message))
# my_message("I love you")\


def repeat(n) :   # 실행 횟수를 인자로 넘겨받아 횟수만큼 반복하는 데코레이터
      def x(func):
            def wrapper(msg) :
                  for i in range(0,n):
                        func(msg)
            return wrapper
      return x

@repeat(3)
def my_message(msg) :
      print("bmkim 메시지 : " + msg)
# =
# my_message = repeat(3)(my_message)

my_message("I love you")