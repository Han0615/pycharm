class A :
    def __init__(self) : self.a = 3; self.b = 5
    def m1(self) : return self.a + self.b

class B(A) :
    def test1(self) :
        print(self.a)
    def test2(self) :
        print(str(self.m1()))

ob = B()
ob.test1()
ob.test2()


class A:
    pass
class B(A) :
    pass

print(A.__base__)   # <class 'object'>
print(B.__base__)   # <class '__main__.A'>
#14.2--------------------------------------------------------------------
class A :
    def __init__(self) : self.a = 3; self.b = 5
    def m1(self) : return self.a + self.b

class B(A) :
    def m1(self) :
        return 7
    def test1(self) :
        print(self.a)
    def test2(self) :
        print(str(self.m1()))

ob = B()
ob.test2()  # 7


class A :
    def __init__(self) : self.a = 3; self.b = 5
    def m1(self) : return self.a + self.b

class B(A) :
    def m1(self, n):    # 메서드 재정의하면서 매개변수 n 추가
        return 7 + n
    def test1(self) :
        print(self.a)
    def test2(self) :
        print(str(self.m1()))

ob = B()
ob.test2()              # 재정의하면서 추가된 매개변수 n이 주어지지 않았기 때문에 오류 발생 (메서드 재정의하면서 매개변수 n을 추가한 행위 자체는 문법적으로 문제 없음)


class A :
    def __init__(self) : self.a = 3; self.b = 5
    def m1(self) : return self.a + self.b
class B(A) :
    def m1(self, n):
        k = super().m1()    # super() 사용하여 기존 부모의 로직인 a + b를 그대로 가져와 (a + b) + n 으로 재정의하기
        return k + n
    def test1(self) :
        print(self.a)
    def test2(self) :
        print(str(super().m1()))

ob = B()
ob.test1()
ob.test2()
#14.3---------------------------------------------------------------------
class Shape :
    def __init__(self) :
        print("Shape 생성자")
        self.x = 0
        self.y = 0
    def __del__(self) :
        print("Shape 소멸자")

class Rectangle(Shape) :
    def __init__(self) :
        print("Rectangle 생성자")
        self.width = 0
        self.height = 0
    def __del__(self) :
        print("Rectangle 소멸자")

r = Rectangle() # Rectangle 생성자


class Shape :
    def __init__(self) :
        print("Shape 생성자")
        self.x = 0
        self.y = 0
    def __del__(self) :
        print("Shape 소멸자")

class Rectangle(Shape) :
    def __init__(self) :
        Shape.__init__(self)
        print("Rectangle 생성자")
        self.width = 0
        self.height = 0
    def __del__(self) :
        print("Rectangle 소멸자")
        Shape.__del__(self)

r = Rectangle()


class Shape :
    def __init__(self) :
        print("Shape 생성자")
        self.x = 0
        self.y = 0
    def __del__(self) :
        print("Shape 소멸자")

class Rectangle(Shape) :
    def __init__(self) :
        super().__init__()
        print("Rectangle 생성자")
        self.width = 0
        self.height = 0
    def __del__(self) :
        print("Rectangle 소멸자")
        super().__del__()

r = Rectangle()
#14.4------------------------------------------------------------------
class A :
    def __init__(self, x) : self.x = x
    def getX(self): return self.x

class B :
    def __init__(self, x) : self.x = x
    def getSquare(self) : return self.x*self.x

class C(A,B) :
    def __init__(self, x) : A.__init__(self, x); B.__init__(self, x)
    def getTriple(self) : return self.getX() * self.getSquare()

ob = C(3)
print(ob.getTriple()


class C(A,B) :
    def __init__(self, x) : super().__init__(self, x)
    def getTriple(self) : return self.getX() * self.getSquare()


class A :
    def __init__(self, x) : self.x = x
    def getX(self) : return self.x
    def print(self) : print("A")

class B :
    def __init__(self, x) : self.x = x
    def getSquare(self) : return self.x*self.x
    def print(self) : print("B")

class C(A,B) :
    def __init__(self, x) : super().__init__(x)
    def getTriple(self) : return self.getX() * self.getSquare()

ob = C(3)
ob.print()  # A -> A클래스의 print 메서드가 실행됨


print(A.mro())  # [<class '__main__.A'>, <class 'object'>]
print(B.mro())  # [<class '__main__.B'>, <class 'object'>]
print(C.mro())  # [<class '__main__.C'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>]
# -> C 클래스의 경우 여러 클래스에서 동일한 메서드나 변수가 있을 경우 C클래스에서 먼저 찾고, 없으면 A, 없으면 B, 최종적으로 object 에서 찾는다는 의미, 우선순위가 A가 앞에 있었으므로 ob.print()에서 A가 출력되었던 것

B.print(ob) # B, B 클래스의 print 메서드를 실행하고자 한다면 "ob.print()" 대신 이와 같이 작성


class A :
    def __init__(self) : print("A")
class B(A) :
    def __init__(self) : print("B"); A.__init__(self)
class C(A) :
    def __init__(self) : print("C"); A.__init__(self)
class D(B, C) :
    def __init__(self) : print("D"); B.__init__(self); C.__init__(self)

ob = D()    # D B A C A -> 클래스 계층 구조가 다이아몬드 형태이므로 A 클래스 생성자가 B, C 클래스에서 각각 호출되어 두 번 실행


class A :
    def __init__(self) : print("A")
class B(A) :
    def __init__(self) : print("B"); super().__init__()
class C(A) :
    def __init__(self) : print("C"); super().__init__()
class D(B, C) :
    def __init__(self) : print("D"); super().__init__()

ob = D()    # D B C A -> 다이아몬드 계층 구조에 따른 문제점을 고려하여 부모 클래스의 생성자 호출 시 super() 함수 사용
#14.5---------------------------------------------------------------
import abc

class Shape(metaclass=abc.ABCMeta) :
    def __init__(self) :
        print("Shape 생성자")
        self.x = 0
        self.y = 0
    def __del__(self) :
        print("Shape 소멸자")
    @abc.abstractmethod
    def getName(self) : return  # 추상 메서드를 구현하지 않았기 때문에 아직 추상 클래스에서 일반 클래스가 되지 않아서 객체 생성 불가

ob = Shape()                    # 때문에 객체 생성시 오류 발생


class MyRectangle(Shape) :
    def __init__(self) :
        print("MyRectangle 생성자")
        self.width = 0
        self.height = 0
    def __del__(self) :
        print("MyRectangle 소멸자")

ob = MyRectangle()  # MyRectangle 클래스가 추상 클래스인 Shape 클래스를 상속받았으나, 추상 메서드인 getName을 일반 메서드로 재정의 해주지 않아 MyRectangle 클래스 역시 추상 클래스로 처리 -> 객체 생성 시 오류 발생


import abc

class Shape(metaclass=abc.ABCMeta) :
    def __init__(self) :
        print("Shape 생성자")
        self.x = 0
        self.y = 0
    def __del__(self) :
        print("Shape 소멸자")
    @abc.abstractmethod
    def getName(self) : return

class MyRectangle :
    def __init__(self) :
        print("MyRectangle 생성자")
        self.width = 0
        self.height = 0
    def __del__(self) :
        print("MyRectangle 소멸자")
    def getName(self): return "MyRectangle" # getName 메서드 구현

Shape.register(MyRectangle)                 # getName 메서드를 구현한 MyRectangle 클래스를 정의한 후, register 메서드를 사용하여 MyRectangle 클래스를 구현 클래스로 등록

ob = MyRectangle()

print('Subclass:', issubclass(MyRectangle, Shape))  # Subclass: True -> MyRectangle 클래스가 Shape 클래스의 자식 클래스
print('Instance:', isinstance(ob, Shape))           # Instance: True -> ob 가 Shape 클래스의 인스턴스


import abc

class Shape(metaclass=abc.ABCMeta) :
    def __init__(self) :
        print("Shape 생성자")
        self.x = 0
        self.y = 0
    def __del__(self) :
        print("Shape 소멸자")
    @abc.abstractmethod
    def getName(self) : return

class MyRectangle(Shape) :
    def __init__(self) :
        print("MyRectangle 생성자")
        self.width = 0
        self.height = 0
    def __del__(self) :
        print("MyRectangle 소멸자")
    def getName(self): return "MyRectangle"

ob = MyRectangle()

print('Subclass:', issubclass(MyRectangle, Shape))  # Subclass: True -> MyRectangle 클래스가 Shape 클래스의 자식 클래스
print('Instance:', isinstance(ob, Shape))           # Instance: True -> ob 가 Shape 클래스의 인스턴스


import abc

class Shape(metaclass=abc.ABCMeta) :
    def __init__(self) :
        self.x = 0
        self.y = 0
    @abc.abstractmethod
    def getString(self):
        return "x : " + str(self.x) + ", y: " + str(self.y)

class MyRectangle(Shape) :
    def __init__(self) :
        super().__init__()
        self.width = 0
        self.height = 0
    def getString(self) :
        return super().getString() + ", width : " + str(self.width) + ", height : " + str(self.height)

ob = MyRectangle()
print(ob.getString())
#14.6---------------------------------------------------
class A :
    def __init__(self) :
        self.x = 2
    def f(self) : print("kkk")

class B(A) :
    def __init__(self) :        # B가 A를 상속받아 __init__ 와 f를 재정의
        self.x = 0
    def f(self) : print("hhh")

c = [B(), A()]

for ob in c :   # c에 저장된 B(), A() 객체 순서대로 실행
    print(ob.x) # x 실행, B()와 A() 객체에 맞게 A.x, B.x 가 각각 실행됨 (다형성, 같은 이름이지만 다르게 출력)
    ob.f()      # ob.f() 호출 시, 실행 중에 ob의 클래스가 A인지 B인지 보고 적절한 f를 연결하여 연결 (동적 바인딩) -> B() 순서이면 그에 맞는 B.f 인 kkk 출력, A() 순서이면 그에 맞는 A.f 인 kkk 출력


class A :
    def __init__(self) :
        self.x = 2
    def f(self) : print("kkk")

class B(A) :
    def __init__(self) :
        self.x = 0
    def f(self) : print("hhh")

class C :
    def __init__(self) :
        self.x = 7
    def f(self) : print("ooo")

I = [B(), A(), C()]
for ob in I :
    if (issubclass(ob.__class__, A)) :
        print(ob.x)
        ob.f()
#14.7------------------------------------------------------------------
class MyClass :
    def m1(self) :
        print("인스턴스 메서드 호출됨")
        return self

    @staticmethod
    def m2():
        print('정적 메서드 호출됨')
        return

    @classmethod
    def m3(cls):
        print('클래스 메서드 호출됨')
        return cls

inst = MyClass()
inst.m1()
MyClass.m2()
MyClass.m3()


class ClassMethodExample :
    def __init__(self, x, y, z) : self.x = x; self.y = y; self.z = z

    @classmethod
    def sample_a(cls): return cls(0,0,0)
    @classmethod
    def sample_b(cls, x) : return cls(x,0,0)
    @classmethod
    def sample_c(cls, x, y, z) : return cls(x,y,z)

    def add(self): return self.x + self.y + self.z

inst1 = ClassMethodExample.sample_a()
print(inst1.add())
inst2 = ClassMethodExample.sample_b(3)
print(inst2.add())
inst3 = ClassMethodExample.sample_c(1,3,5)
print(inst3.add())