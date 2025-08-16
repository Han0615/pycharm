import os, time  # os: 파일/디렉터리 정보, time: 시간 관련 기능 가져오기

print("파일 명 입력 >> ")  # 사용자에게 파일/디렉터리 이름 입력 요청
name = input()  # 입력받은 이름을 name에 저장

if os.path.exists(name):  # 입력한 이름이 실제로 존재하는지 확인
    if os.path.isfile(name):  # 이름이 파일인지 확인
        t = time.asctime(time.localtime(os.path.getmtime(name)))  # 파일 수정 시간 가져오기
        print(name + " : 파일" + "\t파일 크기: " + str(os.path.getsize(name)) + "\t수정 시간 : " + t)  # 파일 정보 출력
    elif os.path.isdir(name):  # 이름이 디렉터리인지 확인
        t = time.asctime(time.localtime(os.path.getmtime(name)))  # 디렉터리 수정 시간 가져오기
        print(name + " : 디렉터리" + "\t크기: " + str(os.path.getsize(name)) + "\t수정 시간 : " + t)  # 디렉터리 정보 출력
        fnames = os.listdir(name)  # 디렉터리 안의 파일/폴더 목록 가져오기
        for f in fnames:  # 각 파일/폴더에 대해 반복
            t = time.asctime(time.localtime(os.path.getmtime(os.path.join(name, f))))  # 각 파일/폴더의 수정 시간
            print("\t파일명 : " + f + "\t파일 크기: " + str(os.path.getsize(os.path.join(name, f))) + "\t수정 시간 : " + t)  # 파일/폴더 정보 출력
    else:
        print(name + " 접근 불가")  # 파일도 디렉터리도 아닌 경우
else:
    print("입력한 이름의 파일이나 디렉터리가 존재하지 않습니다.")  # 이름이 존재하지 않는 경우