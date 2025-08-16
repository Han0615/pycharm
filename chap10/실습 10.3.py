import numpy as np

cnt = 0
array = np.zeros(100)   # 0으로 채워진 100크기의 배열 생성

val = int(input("0과 100 사이의 값을 입력 (그 외의 값을 입력하면 종료) : "))
while (val >= 0 and val <= 100):
    array[cnt] = val    # 첫번째 입력이 50이라면 array[0] = 50 이런식으로 배열에서 해당 위치(cnt)에 값(val) 저장
    cnt += 1            # 입력받은 배열 개수 세기
    val = int(input("0과 100 사이의 값을 입력 (그 외의 값을 입력하면 종료) : "))

print("정렬 전 성적 : ", end = "")
for x in array:
    print(x, end = " ")
print()

array[:cnt].sort()

print("정렬 후 성적 : ", end = "")
for x in array[:cnt]:
    print(x, end = " ")