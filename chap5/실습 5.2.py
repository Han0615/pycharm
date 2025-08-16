cnt = 0
sum = 0
max = -1;
min = 101

val = int(input("0과 100사이 값 입력(그 외 값 입력하면 실행) : "))

while (val >= 0 and val <= 100) :
    cnt += 1                    # 반복 횟수
    sum += val                  # 총 합
    if val > max : max = val    # 최댓값
    if val < min : min = val    # 최솟값
    val = int(input("0과 100사이 값 입력(그 외 값 입력하면 실행) : "))

if (cnt != 0) : print("평균 : " + str(sum / cnt))
print("최댓값 : " + str(max))
print("최솟값 : " + str(min))
