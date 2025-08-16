import numpy as np

cnt = 0
array = np.zeros(100)   # 0으로 채워진 100크기의 배열 생성

val = int(input("0과 100 사이의 값을 입력 (그 외의 값을 입력하면 종료) : "))
while (val >= 0 and val <= 100):
    array[cnt] = val    # 첫번째 입력이 50이라면 array[0] = 50 이런식으로 배열에서 해당 위치(cnt)에 값(val) 저장
    cnt += 1            # 입력받은 배열 개수 세기
    val = int(input("0과 100 사이의 값을 입력 (그 외의 값을 입력하면 종료) : "))

val = int(input("찾고자 하는 성적을 입력하세요 : "))
idxArray = np.nonzero(array[:cnt] == val)   # 입력받은 val 와 같은 값의 인덱스를 찾아 idxArray 에 저장
if (len(idxArray) == 0): print("원하는 성적이 배열에 존재하지 않습니다.")    # idxArray가 존재하지 않을 경우, 위에서 입력받은 val와 같은 값의 인덱스를 찾아 idxArray에 저장했지만 저장된 값이 없다 즉 idxArray라는 배열의 길이가 0인 경우 종료
else :
    print("원하는 성적은 배열의 ", end = "")
    for idx in idxArray[0]:
        print(idx, end = ",")
    print("인덱스 위치에 존재합니다.")