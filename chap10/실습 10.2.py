import numpy as np

cnt = 0
array = np.zeros(100)   # 0으로 채워진 100크기의 배열 생성

val = int(input("0과 100 사이의 값을 입력 (그 외의 값을 입력하면 종료) : "))
while (val >= 0 and val <= 100):
    array[cnt] = val    # 첫번째 입력이 50이라면 array[0] = 50 이런식으로 배열에서 해당 위치(cnt)에 값(val) 저장
    cnt += 1            # 입력받은 배열 개수 세기
    val = int(input("0과 100 사이의 값을 입력 (그 외의 값을 입력하면 종료) : "))

if (cnt != 0):
    sum = np.sum(array[:cnt])   # array 배열에서 처음부터 cnt 순서 직전까지, 입력받은 값이 [50, 65, 20, 0, 0, 0, .... 0] 이라면 cnt = 3 -> array[:3] 까지의 합 구하기
    max = np.max(array[:cnt])
    min = np.min(array[:cnt])
    print("합 : ", sum, "평균 : ", sum/cnt, "최대 : ", max, "최소 : ", min)