class MyInteger :
    count = 0
    def __init__(self):
        self.val = 0
        MyInteger.count = MyInteger.count + 1   # MyInteger.count 형태로 클래스 변수에 접근
    def add(self, ob):
        return self.val + ob.val
    def substract(self, ob):
        return self.val - ob.val
    def multiply(self, ob):
        return self.val * ob.val
    def divide(self, ob):
        return self.val / ob.val

ob1 = MyInteger(); ob1.val = 3
ob2 = MyInteger(); ob2.val = 5
f = MyInteger.add   # MyInteger.add 형태로 클래스 메서드에 접근
r = f(ob1, ob2)
print(r)

cls = MyInteger     # 클래스도 일종의 객체이므로 변수에 저장하여 사용 가능
ob1 = cls(); ob1.val = 3
ob2 = cls(); ob2.val = 5
f = cls.add
r = f(ob1, ob2)
print(r)
#13.2------------------------------------------------------------------
class Outer:
    class Inner:
        def __init__(self):
            self.you = "bmkim"
        def print(self):
            print("This is an inner class")

    def __init__(self): self.num = 10
    def display_Inner(self):
        inner = self.Inner()    # 외부 클래스에서 내부 클래스 인스턴스 변수나 메서드 사용할 경우 내부 클래스로부터 객체 생성 후 그 객체를 통해 접근
        print(inner.you)

outer = Outer()
outer.display_Inner()


class Outer :
    def __init__(self):
        self.num = 10
    def display_Inner(self):
        inner = self.Inner(self)
        inner.display()

    class Inner:
            def __init__(self, outer): self.outer = outer
            def display(self):   print("This is an inner class : " + str(self.outer.num))


outer = Outer()
outer.display_Inner()


class Outer :
    def __init__(self):
        self.num = 10

    def display_Inner(self):
        class Inner:
            def __init__(self, outer): self.outer = outer
            def display(self): print("This is an inner class : " + str(self.outer.num))

        inner = Inner(self)
        inner.display()

outer = Outer()
outer.display_Inner()
#13.3-------------------------------------------------
lst = [1,2,3]
msg = "Hello"
print(type(lst), type(msg)) # <class 'list'> <class 'str'> -> [1,2,3] 은 클래스 'list'의 하나의 인스턴스 이고, "Hello"는 클래스 'str'의 한 인스턴스

print(type(list), type(str))    # <class 'type'> <class 'type'> -> list 클래스와 str 클래스 모두 type이라는 클래스로부터 만들어진 객체

class myClass :
    pass

print(type(myClass))    # <class 'type'> -> 사용자 정의 클래스 또한 type 이라는 클래스로부터 만들어짐


class Point :
    def __init__(self) :
        self.x = 0; self.y = 0
    def getX(self) :
        return self.x
    def getY(self) :
        return self.y


def Point_init(self) :
    self.x = 3
    self.y = 0
def getX(self) :
    return self.x
def getY(self) :
    return self.y

Point = type("Point",
             (),
             {"__init__" : Point_init,
             "getX" : getX,
            "getY" : getY})

p= Point()
print(p.getX())


class MyClass(object) :
    __metaclass__ = MyMeta
    count = 2


class MyMeta(type):
    def __new__(meta, name, bases, dct):
        print(name, " 클래스 생성 및 반환")
        print(meta, bases, dct)
        return super(MyMeta, meta).__new__(meta, name, bases, dct)
    def __init__(cls, name, bases, dct):
        print(name, " 클래스 초기화")
        print(cls, bases, dct)
        super(MyMeta, cls).__init__(name, bases, dct)

Myclass = MyMeta("MyClass", (), {"count":2})

ob = MyClass()
print(ob.count)
#13.4-------------------------------------------------------
class Triangle :
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def getArea(self):
        return 0.5 * self.base * self.height

class Rectangle :
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def getArea(self):
        return self.width * self.height

def calulateArea(polygon) :
    return polygon.getArea()

t = Triangle(3, 5)
area = calulateArea(t)

r = Rectangle(3, 5)
area = calulateArea(r)
#13.5------------------------------------------------------------
import json

serialized = json.dumps([1, 'byeong', 'kim'])   # json 모듈의 dumps 함수를 이용하여 문자열 형태로 변환(직렬화)
print(serialized[0])
ob = json.loads(serialized)                     # json 모듈의 loads 함수를 이용하여 문자열 형태를 파이썬 타입의 객체로 역변환(역직렬화)
print(ob[0], ob[1], ob[2])


import json

x = [1, 'byeong', 'kim']
f = open("c:\\Temp\\test.txt", "w")
json.dump(x, f)                     # 객체를 파일로 직렬화할 경우는 dumps 함수의 다른 변형인 dump 함수 사용

import json

f = open("c:\\Temp\\test.txt", "r")
x = json.load(f)                    # 파일에 저장된 객체의 내용을 역직렬화 하려면 load 함수 사용
print(x)


import json

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def getX(self):
        return self.x
    def getY(self):
        return self.y

ob = Point(3, 3)
json.dumps(ob)          # 클래스 인스턴스를 JSON 형태로 직렬화 또는 역직렬화 할 경우 추가 작업 필요 -> 현재는 오류 발생


class CustomEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, Point):
            return {'__{}__'.format(o.__class__.__name__): o.__dict__}
        else :
            return o.__dict__

ob = Point(3, 3)
serialStr = json.dumps(ob, cls=CustomEncoder)   # 기본 인코더가 아닌 사용자 정의 인코더를 사용하여 직렬화할 경우는 키워드 인자 'cls'를 사용하여 인코더 지정
print(serialStr)


desStr = json.loads(serialStr)  # 단순히 loads 함수를 사용하여 역직렬화 하면 원래의 클래스 타입 객체가 아니라 dict 타입의 객체로 역직렬화 되어버림
print(desStr.__class__)


def MyDecoder(o):
    if '__Point__' in o:
        a = Point(0,0)
        a.__dict__.update(o['__Point__'])
        return a
    else :
        return o

desStr2 = json.loads(serialStr, object_hook=MyDecoder)  # load() 및 loads() 함수는 딕셔너리를 객체로 변환하는 사용자 정의 함수를 object_hook 매개변수를 이용하여 지정 가능
print(desStr2.__class__)
#13.6------------------------------------------------------------------------
import pickle

class Point:
    def __init__(self, x, y):
        self.x = x; self.y = y
    def getX(self):
        return self.x
    def getY(self):
        return self.y

ob = Point(3, 3)
pickledStr = pickle.dumps(ob)   # pickle 모듈의 dumps 함수를 사용하여 객체 직렬화
print(pickledStr)


import pickle

x = [1, 'byeong', 'kim']
f = open("c:\\Temp\\test.txt", "wb")    # 주의할 점은 파일 오픈 시 반드시 이진 모드로 해야 함!
pickle.dump(x, f)   # 객체를 파일로 직렬화할 경우 JSON과 마찬가지로 dumps 함수의 변형인 dump 함수 사용
f.close()


import pickle

class Point:
    def __init__(self, x, y):
        self.x = x; self.y = y
    def getX(self):
        return self.x
    def getY(self):
        return self.y

ob = Point(3, 3)
pickledStr = pickle.dumps(ob)
ob = pickle.loads(pickledStr)   # 이진 형태로 저장된 내용을 다시 객체로 변환하는 과정, 즉 unpickling 과정은 loads 함수를 사용
print(ob.getX(), ob.getY())


class Point:
    def __init__(self, x, y):
        self.x = x; self.y = y; self.transient = 0
    def getX(self):
        return self.x
    def getY(self):
        return self.y
    def inc(self):
        self.transient += 1


class Point:
    def __init__(self, x, y):
        self.x = x; self.y = y; self.transient = 0
    def getX(self):
        return self.x
    def getY(self):
        return self.y
    def inc(self):
        self.transient += 1

    def __getstate__(self):             # __getstate__() 메서드를 재정의하여 transient 데이터를 직렬화에서 제외시키기
        state = self.__dict__.copy()
        del state['transient']

        return state

    def __setstate__(self, state):      # 위 상태에서는 transient 애트리뷰트가 없는 형태로 역직렬화됨, transient 애트리뷰트를 자동으로 추가하려면 이와 같이 작성
        state['transient'] = 0
        self.__dict__.update(state)
#13.7-------------------------------------------------------------
def upper(func) :
    def wrapper(self) :
        return func(self).upper()
    return wrapper

class Employee(object) :
    def __init__(self):
        self.name = "John"
        self.family = "Doe"

    @upper                  # 데코레이터를 메서드에 부착
    def get_fullname(self):
        return self.name+" "+self.family

e = Employee()
print(e.get_fullname())


def upper(func) :
    def wrapper(*args, **kwargs) :  # 위의 예시는 self 인수만 있고 다른 인수는 없는 메서드에만 적용할 수 있는 데코레이터지만 임의의 인수를 갖는 메서드에 적용하려면 *args와 **kwargs를 인수로 하여 wrapper 함수를 정의하면 된다
        return func(*args, **kwargs).upper()
    return wrapper
#13.8---------------------------------------------------------------------------------
# 클래스 정의
class Test :
    value = 0
    def __init__(self) :
        self.instVal = 0
    @staticmethod
    def setValue(n) :
        Test.value = n
    @staticmethod
    def getValue() :
        return Test.value
    def setInstVal(self, n):
        self.instVal = n
    def getInstVal(self) :
        return self.instVal

# 실행문
Test.setValue(3)    # 객체 생성할 필요 없이 바로 Test 클래스의 setValue 메서드 호출 가능
print(str(Test.getValue()))     # 3

ob1 = Test()
ob2 = Test()

ob1.setInstVal(5)
print(ob2.getInstVal())         # 0
#13.9--------------------------------------------------------------
from MyInteger import MyInteger

p1 = MyInteger(3)
p2 = MyInteger(5)
p1.set_val(p1.get_val() + p2.get_val())

p1.val = p1.val + p2.val


@property
def val(self) :
    return self.val


@val.setter
def val(self, n) :
    if n < 0 :
        self.__val = 0
    else :
        self.__val = n


# MyInteger.py
class MyInteger :
    def __init__(self, n) :
        self.__val = n          # self.val = n <- 생성자 이렇게 초기화해도 됨

    @property
    def val(self) :
        return self.__val

    @val.setter
    def val(self, n) :
        if n < 0 :
            self.__val = 0
        else :
            self.__val = n


p1 = MyInteger(3)
p2 = MyInteger(5)
p1.val = p1.val + p2.val
print(p1.val)