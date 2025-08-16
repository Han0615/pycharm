login = input("아이디 : ")
password = input("패스워드 : ")

login = login.strip().lower()
password = password.strip().lower()

if (login == "bmkim") :
    if (password == "koala") :
        print("아이디 패스워드 모두 일치합니다")
    else :
        print("패스워드가 일치하지 않습니다")
else :
    print("아이디가 일치하지 않습니다")