a = "abc"; b = "abc"; c = "a"; d = "a"; e = "ab"

z = a is b ; print(z)
z = c is d ; print(z)
z = a[0] is c; print(z)
z = a[0:2] is e; print(z)   # 두 자 이상의 부분 문자열은 동일 객체로 취급 X 단일 글자만 가능