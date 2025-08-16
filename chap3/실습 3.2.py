s1Str = input("1번 학생 성적 >> "); s1 = int(s1Str)
S2Str = input("2번 학생 성적 >> "); s2 = int(S2Str)
S3Str = input("3번 학생 성적 >> "); s3 = int(S3Str)

sum = s1 + s2 + s3
avg = sum/3

print("총합" + str(sum), "평균" + str(avg))  # + 기호는 문자열과 문자열, 숫자와 숫자 사이에서만 가능하기 때문에 총합과 평균을 문자열 형태로 변환
