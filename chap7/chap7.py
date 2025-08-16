import sys
print(sys.path) # 시스템 모듈 sys의 path 변수 값 확인

import sys
sys.path.append('c:\\temp') # sys.path 내용 변경

x = input("수식을 입력하시오 : ")
print(sum.sum2n(int(x)))    # 모듈 import 후 모듈명과 함께 원하는 함수명 기술하여 함수 호출

sum1 = sum.sum2n    # import한 함수 자주 사용할 경우 변수에 할당 후, 해당 변수명 사용하여 호출 가능
print(sum1(5))

import sum
import sum  # 모듈 여러번 호출해도 한 번만 실행
print(sum.sum2n(7))

from sum import sum2n   # from 문 사용하여 모듈 특성 속성 가져오기

from sum import sum2n, sumn2m
# 또는
from sum import *   # 모듈 전체 불러오기