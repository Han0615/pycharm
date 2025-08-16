import numpy as np

m1 = np.random.randint(0, 100, (3,3))
print(m1)
m2 = np.random.randint(0, 100, (3,3))
print(m2)
m3 = m1 + m2    # 빈 배열 생성 후 이중 반복문으로 배열 덧셈할 필요 없이 한줄로 처리 가능
print(m3)