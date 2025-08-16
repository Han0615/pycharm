import numpy as np

ROWS = 512
COLS = 512

grayImage = np.random.randint(0, 256, (ROWS, COLS)) # 행이 512, 열이 512개인 0~255 사이 무작위 숫자를 집어넣은 하나의 2차원 배열 생성
binaryImage = grayImage.copy()
avgLevel = np.average(binaryImage)

for r in range(ROWS):
    for c in range(COLS):
        if(grayImage[r][c] >= avgLevel): binaryImage[r][c] = 255    # 현재 반복문 진행중에 grayImage[r][c]가 avgLevel 보다 높다면 회색이미지 복사본인 binaryImage에서 해당 위치를 255로 설정
        else: binaryImage[r][c] = 0

print("회색 이미지")
print(grayImage)
print()
print("이진 이미지")
print(binaryImage) 