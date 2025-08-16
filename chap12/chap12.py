#12.2--------------------------------------------------------------------
class Mytest:
    def f (self, x, y):
        return x + y


class Point:
    def getX(self):
        return self.x
    def getY(self):
        return self.y
    def setX(self, x):
        self.x = x
    def setY(self, y):
        self.y = y
#12.3------------------------------------------------------
class MyTest:               # 1. 클래스 정의
    def f(self, x, y):
        return x + y

ob = MyTest()               # 2. 객체 생성하여, 그 객체의 레퍼런스를 변수에 저장

val = ob.f(3, 4.5)    # 3. 변수를 이용하여 원하는 메서드 호출
# val = f(ob, 3, 4.5) 위 코드를 호출하면 내부적으로 이러한 함수 호출로 바뀌어 실행된다
#12.4----------------------------------------------------------------
class Point:
    def __init__(self):
        self.x = 0; self.y = 0
    def getX(self):
        return self.x
    def getY(self):
        return self.y


p1 = Point()
p2 = Point()

p1.x = p1.x + 3; p1.y = p1.y + 3    # p1과 p2 모두 x, y 인스턴스 변수가 존재하기 때문에 p1.x, p2.x 처럼 객체 식별자와 함께 변수명을 기술해야 함
print(str(p1.getX()) + ", " + str(p1.getY()))

p2.x = p2.x + 6; p2.y = p2.y + 6
print(str(p2.getX()) + ", " + str(p2.getY()))


class Rectangle:
    def __init__(self):
        self.origin = Point();  # 인스턴스 변수에는 기본 자료형 변수 뿐 아니라 객체의 레퍼런스를 저장할 수 있는 변수를 선언할 수 있음 (Rectangle 클래스를 좌표에 대응하는 Point 클래스를 이용하여 정의)
        self.width = 0;
        self.height = 0;


class Point:
    def __init__(self):
        self.x = 0; self.y = 0
    def getX(self):
        return self.x
    def getY(self):
        return self.y

ob = Point();
print(getattr(ob, "x"))     # 0
print(hasattr(ob, "y"))     # True
print(hasattr(ob, "z"))     # False
setattr(ob, "y", 3)
print(getattr(ob, "y"))     # 3
delattr(ob, "y")
print(hasattr(ob, "y"))     # False


ob = Point()
ob.z = 5    # 인스턴스 변수 초기화
print(hasattr(ob, "z"))     # True


class Point:
    def __init__(self, x, y):
        self.x = x; self.y = y
    def getX(self):
        return self.x
    def getY(self):
        return self.y

p = Point(4,4)  # 따로 객체 생성 후 변수에 메서드 호출 할 필요 없이 생성자( __init__()) 메서드 선언 덕분에 초기 값을 인수로 넘겨주면 됨
print(str(p.getX()) + ", " + str(p.getY()))
#12.5-----------------------------------------------------------
# MyInteger.py
class MyInteger :
    def __init__(self):
        self.val = 0
        print("생성자 호출")
    def __del__(self):
        print("소멸자 호출")
    def add(self, ob):
        return self.val + ob.val
    def substract(self, ob):
        return self.val - ob.val
    def multiply(self, ob):
        return self.val * ob.val
    def devide(self, ob):
        return self.val / ob.val
    

ob1 = MyInteger()
ob2 = ob1           # ob2 로도 참조하기 때문에 ob1이 삭제되어도 소멸자 호출은 출력되지 않음
del ob1
print("프로그램 종료")
#12.6-------------------------------------------------------
class ClassVariable:
    classVariable = 0                       # 클래스 변수

    def __init__(self):
        self.instVariable = 0               # 인스턴스 변수
    def setVariable(self, n):
        ClassVariable.classVariable = n     # 클래스 변수 설정
    def getVariable(self):
        return ClassVariable.classVariable  # 클래스 변수 반환
    def setInstVariable(self, n):
        self.instVariable = n               # 인스턴수 변수 설정
    def getInstVariable(self):
        return self.instVariable            # 인스턴스 변수 반환

ob1 = ClassVariable()                       # 객체 1 생성
ob2 = ClassVariable()                       # 객체 2 생성

ob1.setVariable(3)                          # ob1이 바꿨지만 클래스 변수이므로 해당 클래스를 참조하는 모든 객체에서 3으로 바뀜
print(ob2.getVariable())

ob1.setInstVariable(5)                      # ob1이 바꿨고 인스턴스 변수이므로 해당 객체에서만 5로 바뀜
print(ob2.getInstVariable())                # 그대로 0


print(ClassVariable.classVariable)          # 클래스 변수 이므로 전에 설정한 3 그대로
#12.7------------------------------------------------------------------------
ob1 = MyInteger()
ob1.x = 3
ob2 = MyInteger()
print(ob1.__dict__)
print(ob2.__dict__)
print(ob1.__doc__)
ob.__doc__ = "test"
print(ob1.__doc__)
print(MyInteger.__name__)
print(ob2.__module__)
print(MyInteger.__base__)
#12.8------------------------------------------------------------------------------

# FirstClass.py

class FirstClass :
    def __init__(self):
        self.field1 = 0
    def method1(self):
        self.field1 = 3     # 클래스 멤버는 어디서든 접근 가능
    def method2(self):
        print(self.field1)

# SecondClass.py
from FirstClass import FirstClass

class SecondClass :
    def method3(self) :
        ob = FirstClass()
        ob.field1 = 5       # 다른 클래스에서도 객체 생성 후 그 객체를 통해 멤버 직접 접근 가능


# FirstClass.py (변수)

class FirstClass :
    def __init__(self):
        self.__field1 = -1  # 변수의 이름을 "__" 로 시작하여 접근을 허용하지 않음
        self.field1 = 0
    def method1(self):
        self.__field1 = 1
        self.field1 = 3
    def method2(self):
        print(self.__field1)
        print(self.field1)

ob = FirstClass()
print(ob.field1)
print(ob.__field1)  # 해당 변수에 접근할 수 없어 오류 발생

print(ob.__dict__)  # 인스턴스 변수들 목록 확인해보니 _FirstClass__field1 로 이름이 바뀌어 있음

print(ob._FirstClass__field1)   # 바뀐 이름으로 호출하니 접근 가능 -> 변수 이름을 바꿔치기해서 접근하지 못하는 것 처럼 보이게 함


# FirstClass.py (메서드)
class FirstClass :
    def __init__(self):
        self.field1 = 0
    def __method1(self):    # 메서드도 마찬가지로 메서드명 앞에 __ 붙여서 접근 제어
        self.field1 = 3
    def method2(self):
        self.__method1()

ob = FirstClass()
ob.method2()
ob.__method1()  # 해당 메서드는 접근 제어되었기 때문에 오류 발생
#12.9------------------------------------------------------------------------------

# MYInteger.py

class MyInteger :
    def __init__(self, n):
        self.__val = n
    def get_val(self) :     # 메서드 앞에 get_ 을 붙여 getter 메서드 선언 (접근제어 변수 읽을 수 있음)
        return self.__val
    def set_val(self, n) :  # 메서드 앞에 set_ 을 붙여 setter 메서드 선언 (접근제어 변수 설정, 수정, 유효성 검사 가능)
        if n < 0 :
            self.__val = 0
        else :
            self.__val = n
#12.10------------------------------------------------------------------------------
class Test :
    def __init__(self): self.x = 0  # 인스턴스 변수로 선언한 경우는 객체가 살아 있는 동안 계속 유효하며 클래스 내 어디서든 접근 가능
    def f(self) : self.x += 1
    def g(self) : print(self.x)


class Test :
    def __init__(self): self.x = 0
    def f(self) : self.x += 1; y = 3    # 지역변수는 메서드가 호출되는 시점에 생성되었다가 메서드 종료 지점에서 사라짐
    def g(self) : print(self.x); print(y)   # y에 접근해도 이미 지역변수는 f() 가 끝난 시점에서 사라졌음 -> 오류 발생


class Test :
    def __init__(self): self.x = 0; self.shared = 0     # 인스턴스 변수(shared) 선언
    def f(self) : self.x += 1; self.shared = 3          # 인스턴스 변수 3으로 바꿈
    def g(self) : print(self.x); print(self.shared)     # 인스턴스 변수는 메서드 변수가 아니기에 객체가 살아있는 동안 그대로 유지 -> f()에서 바꾼 3으로 출력


y = [] 
class Test :
    def f(self) : global y; y.append(3)     # 전역변수 y 선언

class Test2 :
    def g(self) : print(y)                  # 전역변수이기 때문에 다른 클래스에서도 사용 가능

ob = Test()
ob2 = Test2()
ob.f()
ob2.g()