import numpy as np

x = np.array([0,1,2,3]) # 리스트을 사용하여 1차원 배열 생성
x = np.array((2,3,1,0)) # 튜플을 사용하여 1차원 배열 생성

x = np.array([2,3,1,0]); print(x.shape)                     # shape 속성을 통해 배열의 크기 확인
x = np.array([[1,2,3], [4,5,6]]); print(x.shape)            # 리스트의 리스트 사용하여 2차원 배열 생성
x = np.array([[[1,2],[3,4]],[[5,6],[7,8]]]); print(x.shape) # 튜플의 튜플 사용하여 2차원 배열 생성

x = np.array([[1,2], [4,5,6]], dtype=object); print(x.shape)                        # 2차원 이상 배열인 경우, 구성 원소의 차원이 동일할 필요 X
x = np.array([[[1,2],[3,4], [0,0] ], [[5,6], [7,8]]], dtype=object); print(x.shape) # 그런 경우 배열의 크기는 크기가 일치하는 차원의 크기까지만 출력
x = np.array([[[1,2], [3,4]], [[5,6], [7,8, 9]]], dtype=object); print(x.shape)

x = np.array([[1, 2.0], [0,0], (1+1j, 3.)]); print(x)   # 초기화 값이 굳이 동일 타입일 필요 없으며, 정수 실수 복소수 혼합해 사용 가능 -> 한 값이 복소수이면 그에 맞추어 모든 값들이 복소수 형태로 출력


x = np.zeros((2,2)) # 모든 값이 0인 2X2 배열 생성
print(x)

x = np.ones((2,2))  # 모든 값이 1인 2X2 배열 생성
print(x)

x = np.full((2,2), 3)   # 인수(3)로 주어진 상수 값을 갖는 배열 생성
print(x)

x = np.eye(2)   # 인수로 주어진 차원의 단위행렬 생성 -> 단위행렬은 주대각선(왼쪽 위에서 오른쪽 아래로 가는 대각선)의 요소가 1이고, 나머지 요소는 모두 0인 정사각 행렬
print(x)

x = np.random.random((2,2)) # 임의의 값으로 채워진 배열 생성
print(x)


x = np.arange(5)                # [0 1 2 3 4]   arange 함수로 범위 값을 갖는 배열 생성
x = np.arange(2,5,dtype=float)  # [2. 3. 4.]
x = np.arange(2,4,0.3)          # [ 2. 2.3 2.6 2.9 3.2 3.5 3.8]

x = np.linspace(1.,3.,5); print(x)   # [ 1. 1.5 2. 2.5 3.]  linspace 함수로 개수를 정해 같은 간격으로 이루어진 배열 생성


x = np.indices((3,3)); print(x) # 튜플 (3,3)의 길이만큼 한 차원 추가된 2X3X3 행렬 생성, x축은 고정되고 y가 1씩 증가하는 형태와 y는 고정되고 x축이 1씩 증가하는 형태로 초기화
#10.3-------------------------------------------------------------------
x = np.array([1,2,3])
print(x[0], x[1], x[2])             # 1 2 3
x[0] = 5; print(x)                  # [5 2 3]

y = np.array([[1,2,3], [4,5,6]])
print(y[0,0], y[1,0])               # 1 4
y[1,2] = 7; print(y)                # [[1 2 3] [4 5 7]]

x = np.array([[1,2,3], [4,5,6], [7,8,9]])
y = x[:2, 1:]; print(y) # [[2 3] [5 6]]

y[0,0] = 0  # 슬라이싱된 배열은 원본 배열과 같은 데이터 참고
print(x)    # 원본 배열 역시 수정 [[1 0 3] [4 5 6] [7 8 9]]

y = x[1, :]     # 1차원 배열로 생성 [4 5 6]
print(y.shape)  # (3,)
y = x[1:2, :]   # 2차원 배열로 생성 [[4 5 6]]
print(y.shape)  # (1,3)

y = x[[0,1,1], [0,1,2]] # 인덱스 리스트를 이용해 여러 원소 지시 -> [행, 열]의 세 쌍을 가리킴 [[0,1,1], [0,1,2]] 에서 (0,0) (1,1) (1,2)
print(y)

x = np.array([[1,2,3], [4,5,6], [7,8,9]])
cols = [0,1,1]
y = x[np.arange(3), cols]; print(y) # y = x[[0,1,2], [0,1,1]]
x[np.arange(3), cols] += 1          # 고급 인덱싱으로 선택한 x의 요소들에 1 더하기
print(x)


x = np.array([[1,2,3], [4,5,6], [7,8,9]])

bx = (x % 2 == 0)   # 2의 배수에 대한 불리안 배열 생성
print(bx)

y = x[bx]           # 불리안 배열을 이용한 원소 취사선택
print(y)
#10.4--------------------------------------------------------------
x = np.array([[1,2],[3,4]], dtype=np.float64)
y = np.array([[5,6],[7,8]], dtype=np.float64)

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(np.sqrt(x))   # sqrt() 이용해 제곱근 구하기


x = np.array([[1,2],[3,4]], dtype=np.float64)
y = np.array([[5,6],[7,8]], dtype=np.float64)
v = np.array([1,2])
w = np.array([3,4])

print(v.dot(w)) # 벡터의 내적 곱 -> 11 (1x3 + 2x4)

print(x.dot(v)) # 벡터와 행렬 곱 -> [5 11] ([[1,2] x [1,2] , [3,4] x [1,2]])

print(x.dot(y)) # 행렬끼리 곱 -> [[19 22] [43 50]] (각 행과 열 곱하기)

x = np.array([[1,2],[3,4]])
y = x.T     # 배열 객체의 T 속성을 사용해 전치행렬, 즉 대각선 원소들을 기준으로 대칭되는 요소끼리 바꾸기
print(y)    # [[1 3] [2 4]]

sum = np.sum(x); print(sum)                     # sum 함수를 통한 배열 연산, 모든 원소의 합 -> 10
col_sums = np.sum(x, axis=0); print(col_sums)   # 각 열별 합 -> [4 6]
row_sums = np.sum(x, axis=1); print(row_sums)   # 각 행별 합 -> [3 7]
#10.5-------------------------------------------------------------------------------------
import numpy as np

x = np.array([[1,2,3], [4,5,6]])
y = x.reshape(6, order='C'); print(y)   # [1 2 3 4 5 6]
y = x.reshape(6, order='F'); print(y)   # [1 4 2 5 3 6]

x = np.array([1,2,3,4,5,6])
y = x.reshape((2,3), order='C'); print(y)   # [[1 2 3] [4 5 6]]
y = x.reshape((2,3), order='F'); print(y)   # [[1 3 5] [2 4 6]]

x = np.array([1,2,3,4,5,6])
x.reshape((3,3)); print(x) # 배열의 원소 개수가 달라 배열 재구성 X

x = np.zeros((8,8,3)); print(x.shape)   # (8,8,3)
y = x.reshape((64,3)); print(y.shape)   # (64,3)

x = np.zeros((8,8,3)); print(x.shape)   # (8,8,3)
y = x.reshape((-1,3)); print(y.shape)   # 특정 차원의 값을 -1로 지정하여 차원의 크기와 전체 원소의 수를 고려하여 자동으로 결정 (64,3)
#10.6------------------------------------------------------------
import numpy as np

x = np.array([[1,2,3], [4,5,6], [7,8,9]])
v = np.array([1,0,1])
y = np.zeros(x.shape)

for i in range(len(x)):
    y[i, :] = x[i, :] + v
#10.7-------------------------------------------------------------
import numpy as np
x = np.array([1,2,3,4,5])
for i in range(len(x)): print(x[i]) # len함수를 이용해 배열 원소의 크기를 구한 후, range 객체를 사용하여 인덱스 값을 얻고, 그 위치에 해당하는 원소의 값 출력


import numpy as np

x = np.array([1,2,3,4,5])
sum = 0
for i in range(len(x)): sum += x[i]
print("합 : ", sum)
print("평균 :", sum / len(x))

x = np.array([1,2,3,4,5])
print("합 : ", np.sum(x))        # NumPy에서 이미 함수로 제공
print("평균 : ", np.average(x))


x = np.array([1,2,3,4,5])
max = x[0]; maxpos = 0
for i in range(len(x)):
    if x[i] > max:
        max = x[i]; maxpos = i
print("최대 : ", max, "최대 위치 : ", maxpos)

min = x[0]; minpos = 0
for i in range(len(x)):
    if x[i] < min:
        min = x[i]; minpos = i
print("최소 : ", min, "최소 위치 : ", minpos)

x = np.array([1,2,3,4,5])
print("최대 : ", np.max(x), "최대 위치 : ", np.argmax(x)) # NumPy 함수로 제공
print("최소 : ", np.min(x), "최소 위치 : ", np.argmin(x))
#10.8---------------------------------------------
import numpy as np

a = np.array([3,5,7,2,1])
x = np.sort(a); print(x); print(a) # sort 함수 -> 원본(a)을 건드리지 않고 변환한 값을 x에 저장
y = a.sort(); print(y); print(a)   # sort 메서드 -> 원본(a) 자체를 건드리는 메서드로 원본(a)을 변환시키고 y에 반환값을 저장하지 않음


a = np.array([[3,7,1], [5,4,2]])
a.sort(); print(a)                        # 기본 값(-1)은 행 기준 정렬 -> [[1 3 7] [2 4 5]]

a = np.array([[3,7,1], [5,4,2]])
a.sort(0); print(a)                       # 열 기준(0) 정렬 [3 5] [7 4] [1 2] -> [[3 4 1] [5 7 2]]

a = np.array([[3,7,1], [5,4,2]])
a.sort(1,'heapsort'); print(a)  # 행(1) 정렬 -> [[1 3 7] [2 4 5]]


dtype = [('학번', int), ('이름', 'S10'), ('성적', int)]
values = [(5, 'bmkim', 77), (2, 'gdhong', 66), (3, 'hglee', 88)]
students = np.array(values, dtype=dtype)    # dtype 데이터 타입에 맞춰서 values 값들로 넘파이 배열 생성
students.sort(order='학번')                  # 학번 기준 정렬
print(students)


a = np.random.randint(1,10,5)   # 1~9 까지 무작위 숫자 5개 생성
print(a)
a.sort()                                      # 오름차순 정렬
print(a)
x = a[::-1]; x[0] = 11                         # [::-1] -> 처음부터 끝까지 역순으로
print(x)
print(a)
#10.9----------------------------------------------------------
a = np.array([4,5,0,1,0])
print(np.nonzero(a))            # nonzero 함수를 통해 배열의 원소 중 0이 아닌 원소의 위치 찾기[0 1 3]
x = a[np.nonzero(a)]; print(x)  # 반환된 인덱스 배열을 이용해 해당 원소 추출[4, 5, 1]


a = np.array([[1,0,3], [0,5,7], [0,0,8]])
print(np.nonzero(a))    # 배열이 2차원 이상이라면 튜플 형태로 위치 반환 (0,0), (0,2), (1,1), (1,2), (2,2) 총 5개 ->([0 0 1 1 2], [0 2 1 2 2])
x = a[np.nonzero(a)]; print(x)  # [1 3 5 7 8]

a = np.array([[1,0,3], [0,5,7], [0,0,8]])
print(np.nonzero(a > 3))            # ([1 1 2], [1 2 2])
x = a[np.nonzero(a > 3)]; print(x)  # [5, 7, 8]

a = np.arange(9).reshape((3,3)); print(a)   # 9크기 만큼의 넘파이 배열 (3,3) 형태로 재구성
x = np.where(a > 5); print(x)               # where 함수에 조건 기술하여 nonzero 함수처럼 동작하게 만들기
y = np.where(a < 5, a, -1); print(y)        # 조건에 맞다면 a 그대로, 아니라면 -1로 출력
#10.10---------------------------------------------------------------
hourlyTemperatures = np.array([30, 27, 35]) # 배열 생성

modifyArray(hourlyTemperatures)             # 함수 호출

def modifyArray(b):                         # 메서드 선언
    ...
#10.11------------------------------------------------------------------------
import numpy as np

myArray1 = np.array([1,2,3])
myArray2 = myArray1
myArray2[1] = 0     # 복사된 배열의 원소를 바꾸면 기존 배열의 값도 바뀜
print(myArray1[1], myArray2[1])     # 0 0


myArray1 = np.array([1,2,3])
myArray2 = myArray1.copy()  # copy() 메서드를 사용해 복사한 경우 복사본 객체의 레퍼런스를 넘겨 원소 변경 시 복사본 배열만 변경됨

myArray2[1] = 0
print(myArray1[1], myArray2[1])     # 2 0