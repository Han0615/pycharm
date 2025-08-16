list1 = [1,3,5,7,9]; list2 = [2,4,6,8]
tuple1 = (2,4,6,8); tuple2 = (1,3,5,7,9)
range1 = range(1,6); range = range(6,10)

print(3 in list1); print(3 in tuple1); print(3 in range1) # x in s -> x가 3에 포함되어 있으면 True, 그렇지 않으면 False (T F T)

print(3 not in list1); print(3 not in tuple1); print(3 not in range1) # x not in s -> x가 3에 포함되어 있으면 False, 그렇지 않으면 True (F T F)

print(list1 + list2); print(tuple1 + tuple2); # s + t -> s와 t가 합쳐진 결과를 반환 (range는 지원되지 않음)

print(list1*2); print(2*tuple1); # s * n 또는 n * s -> s를 n번 덧붙인 결과를 반환 (range는 지원되지 않음)

print(list1[0]); print(tuple1[0]); print(range1[0]) # s[i] -> s의 i번째 항목을 반환. 인덱스는 0에서부터 시작 (1 2 1)

print(list1[0:2]); print(tuple1[0:2]); print(range1[0:2]) # s[i:j] -> s의 항목 중 i번째부터 j-1 번째까지의 항목들을 같은 형식으로 반환 ([1,3] (2,4) range(1,3))

print(list1[0:4:2]); print(tuple1[0:2:2]); print(range1[0:8:2]) # s[i:j:k] -> s의 항목 중 i번째부터 k만큼 건너뛰면서 j-1번째까지의 항목들을 같은 형식으로 반환 ([1,5] (2,) range(1,6,2)


print(len(list1)); print(len(tuple1)); print(len(range1)) # len(s) -> s의 길이 반환 (5 4 5)

print(min(list1)); print(min(tuple1)); print(min(range1)) # min(s) -> s 항목 중 가장 작은 항목 반환 (1 2 1)

print(max(list1)); print(max(tuple1)); print(max(range1)) # max(s) -> s 항목 중 가장 큰 항목 반환 (9 8 5)

print(list1.index(5)); print(tuple1.index(2,2,4)); print(range1.index(3)) # s.index(x,i,j) -> s 항목 중 x가 발생하는 첫 번째 위치 값 반환. i 와 j로 그범위를 한정할 수도 있음. 단,range는 범위를 지정할 수 없음. x가 s의 지정된 범위 내에 존재하지 않을 경우 오류 발생 (2 오류 2)

print(list1.count()); print(tuple1.count(3)); print(range1.count(1)) # s.count(x) -> s 항목 중 x가 발생하는 횟수 반환. x가 s에 존재하지 않으면 0 반환. 반드시 x를 지정해주어야 함 (오류 인수 지정X 0 1)


list1[0] = 2; print(list1) # s[i] = x -> s의 i번째 항목을 x로 치환 [2,3,5,7,9]

list1[0:3] = [2,4,6]; print(list1) # s[i:j] = t -> s의 i번째부터 j-1번째까지의 항목을 t로 치환 [2,4,6,7,9]

del list1[0:3]; print(list1) # del s[i:j] -> s의 i번째로부터 j-1번째까지의 항목을 삭제 [7,9]

list1[0:6:2] = [2,6,8]; print(list1) # s[i:j:k] = t -> s의 항목 중 i번째부터 k만큼 건너뛰면서 j-1번째까지의 항목들을 t로 치환 [2,3,6,7,8]

del list1[0:6:2]; print(list1) # del s[i:j:k] -> s의 항목 중 i번째부터 k만큼 건너뛰면서 j-1 번째까지의 항목들을 삭제 [3,7]

s = ["xxx", "yyy", "zzz"]
s += ["aaa", "bbb"]; print(s) # s += t -> s를 t과 합친 결과로 갱신 ["xxx", "yyy", "zzz", "aaa", "bbb"]

s = ["xxx", "yyy", "zzz"]
s *= 2; print(s) # s *= n -> s를 n번 반복한 내용으로 s를 갱신 ["xxx", "yyy", "zzz", "xxx", "yyy", "zzz"]

s = ["xxx", "yyy"]
s.append("zzz"); print(s) # s.append(x) -> s에 x를 추가 ["xxx", "yyy", "zzz"]
s.append(["zzz", "ccc"]); print(s)  # ["xxx", "yyy", ["zzz", "ccc"]]

s = ["xxx", "yyy"]; s.clear(); print(s) # s.clear() -> s를 클리어시킴 []

s = ["xxx", "yyy"]; t = s.copy(); print(t) # s.copy() -> s의 복사본을 반환 ["xxx", "yyy"]

s = ["xxx", "yyy"]; t = ["aaa", "bbb"]
s.extend(t); print(s)   # s.extends(t) -> s를 t와 합친 결과로 갱신 ["xxx", "yyy", "aaa", "bbb"]

s = ["xxx", "yyy", "zzz"]
s.insert(1, "ccc"); print(s) # s.insert(i,x) -> x를 s의 i번째 항목으로 추가. 인덱스는 0부터 시작 ["xxx", "ccc", "yyy", "zzz"]

s = ["xxx", "yyy", "zzz"]
x = s.pop(1); print(x,s) # s.pop(i) -> x의 i번째 항목을 리스트에서 제거하고 그 값을 반환 "yyy" ["xxx", "zzz"]

s = ["xxx", "yyy", "zzz"]
s.remove("xxx"); print(s) # s.remove(x) -> s에서 x를 제거 ["yyy", "zzz"]

s = ["xxx", "yyy", "zzz"]
s.reverse(); print(s) # s.reverse() -> s의 항목들을 역순으로 배치 ["zzz", "yyy", "xxx"]
#9.2---------------------------------------------------------------------------
list1 = []                      # 빈 리스트
list2 = [1,2,3]                 # 여러 항목들을 갖는 리스트
list3 = [x+1 for x in list1]    # [2,3,4], 기존 리스트로부터 생성
list4 = list()                  # 생성자를 이용하여 빈 리스트 생성
list5 = list([1,2,3])           # 생성자를 이용하여 기존 리스트로부터 생성


list1 = [3,9,5,1,7]
list1.sort()                # [1,3,5,7,9]
list1.sort(reverse=True)    # [9,7,5,3,1]
list1 = sorted(list1)       # [1,3,5,7,9]

list1 = ["xanChing", "bmkim", "gkhong", "khlee"]    # 항목이 문자열인 경우 알파벳 순서로 정렬
list1.sort()                # ['bmkim', 'gkhong', 'khlee', 'xanChing']  
list1.sort(reverse=True)    # ['xanChing', 'khlee', 'gkhong', 'bmkim']

list1 = [15,3,7,"xanChing", "bmkim", "gkhong", "khlee"]     # 숫자와 문자열 섞여있을 경우 오류 발생
list1.sort(); print(list1)
list1.sort(reverse=True); print(list1)

list1 = ["XanChing", "bmkim", "Gkhong", "khlee"]
list1.sort(); print(list1)
list1.sort(key=str.lower); print(list1)     # key() 함수 이용해 소문자 또는 대문자로 변환하는 함수 지정

list1 = [(34, "bmkim", "남"), (55, "Gkhong", "여"), (42, "khlee", "남")]
list1.sort(); print(list1)
list1.sort(key=lambda x : x[2]); print(list1)   # 튜플의 세 번째 값으로 정렬

head, tail = list1[0], list1[1:]    # 리스트를 사용하여 반복 처리할 때, head와 tail을 얻어 재귀적으로 호출하는 경우
#9.3-------------------------------------------------------------------------
tuple1 = ()             # 빈 튜플
tuple2 = (1,2,3)        # 여러 항목들을 갖는 튜플
tuple3 = 1,2,3          # tuple3 = (1,2,3)과 동일
tuple4 = tuple()        # 생성자를 이용하여 빈 튜플 생성
tuple5 = tuple([1,2,3]) # 생성자를 이용하여 기존 리스트로부터 생성
tuple6 = tuple((1,2,3)) # 생성자를 이용하여 기존 튜플로부터 생성
tuple7 = tuple("123")   # ('1', '2', '3')


tuple1 = (1,2,3,4,5,6,7,8,9)
tuple2 = tuple1[0::2]

sum = 0
for x in tuple2:
    sum += x

print(tuple2, "평균 : ", str(sum/len(tuple2)))
#9.4-----------------------------------------------------------------
range1 = range(5)       # 0 ~ 4
range2 = range(1,5)     # 1 ~ 4
range3 = range(1,5,2)   # 1, 3


r = range(0,10,2)
print(2 in r)       # True
print(10 in r)      # False
print(r.index(2))   # 1
print(r[2])         # 4
print(r[:3])        # range(0,6,2)


r = range(0,10,2)   # '=='와 '!='를 사용하여 두 range 객체가 같은지 또는 다른지 검사, 이때 두 range 객체가 동일한 객체인지 검사가 아니라, 두 객체가 표현하는 수의 범위가 동일한지 검사
print(r[:3] == range(0,6,2))    # True
print(r[1:3] == range(0,6,2))   # False
#9.5-----------------------------------------------------------------------------
bytes1 = b'i "love" you!'
bytes2 = b"I 'love' you!!"
bytes3 = b'''I 'love' you!!'''
bytes4 = b"""I "love" 'you'"""


bytes1 = b"\xf0\xf1"
bytes2 = b"나는 너를 사랑한다." # 오류
bytes3 = b'1'                # 문자 1에 대응되는 ASCII 코드 값, 즉 16진수로 '\x31' 10진수로 49
bytes4 = b'\x01'             # 숫자 1


bytes1 = bytes(10)          # 숫자 0, 즉 널 값 10개로 이루어진 바이트열
print(bytes1)               

bytes2 = bytes(range(10))   # 0 ~ 9의 수로 이루어진 바이트열
print(bytes2)

bytes3 = bytes(bytes(1))    # bytes1을 복사하여 만들어진 바이트열
print(bytes3)


s = "I love you"
t = s.replace("I", "You")   # 문자열의 특정 문자 바꿀 경우 replace() 사용

s = b"I love you"   # <- 바이트열에 적용
t = s.replace(b"I", b"You")


bytes0 = bytearray(b'abcd')     # 바이트 열 상수를 이용하여 생성
print(bytes0)                   # bytearray(b'abcd')
bytes1 = bytearray(10)          # 숫자 0, 즉 널 값 10개로 이루어진 바이트 열
print(bytes1)
bytes2 = bytearray(range(10))   # 0 ~ 9의 수로 이루어진 바이트 열
print(bytes2)
bytes3 = bytearray(bytes1)      # bytes1을 복사하여 만들어진 바이트 열
print(bytes3)


s = bytearray(b"I love you")
s[0] = 50                               # s 자체를 변경

s = bytearray(b"I love you")
t = s.replace(b"I", b"You") # s가 변경되는 것이 아니라 새로운 값을 갖는 객체가 반환
#9.6-------------------------------------------------------------------------------------
s = set([1,2,3])
f = frozenset([1,2,3])  # 원소들의 리스트를 인수로 생성 가능

s = {1,2,3}             # set 객체(frozenset은 제외)는 이 외에 집합 기호를 사용하여 생성 가능


# len(s) -> 집합 s의 원소 수 반환

# x in s -> x가 집합 s에 소속되는지 여부를 반환, 소속되면 True, 그렇지 않으면 False 반환

# x not in s -> in 연산과 반대

s = set([1,2,3]); t = {3,4,5}; print(s.isdisjoint(t))   # s.isdisjoint(t) -> 집합 s와 t에 같은 원소가 있는지 검사 False
s = set([1,2,3]); t = {4,5,6}; print(s.isdisjoint(t))   # True

s = set([1,2,3]); t = {3,4,5}; print(s.issubset(t))     # s.issubset(t) -> 집합 s가 집합 t의 부분집합인지 검사    False
s = set([1,2,3]); t = {1,2,3,4,5}; print(s.issubset(t)) # True

s = {1,2,3}; t = {1,2,3,4,5}; print(s <= t) # s <= t -> 집합 s가 집합 t의 부분집합인지 검사   True
s = {1,2,3}; t = {1,2,3}; print(s <= t)     # True
s = {1,2,3}; t = {2,3,4}; print(s <= t)     # False

s = {1,2,3}; t = {1,2,3,4,5}; print(s < t)  # s < t -> 집합 s가 집합 t의 진부분집합인지 검사 True
s = {1,2,3}; t = {1,2,3}; print(s < t)      # False
s = {1,2,3}; t = {2,3,4}; print(s < t)      # False

s = set([1,2,3]); t = {3,4,5}; print(t.issuperset(s))   # s.issuperset(t) -> 집합 s가 집합 t의 수퍼집합인지 검사  False
s = {1,2,3}; t = {1,2,3,4,5}; print(s.issuperset(s))    # True

s = {1,2,3}; t = {1,2,3,4,5}; print(t >= s) # s >= t -> 집합 t가 집합 s의 부분집합인지 검사   True
s = {1,2,3}; t = {1,2,3}; print(t >= s)     # True
s = {1,2,3}; t = {2,3,4}; print(t >= s)     # False

s = {1,2,3}; t = {1,2,3,4,5}; print(t > s)  # s > t -> 집합 t가 집합 s의 진부분집합인지 검사   True
s = {1,2,3}; t = {1,2,3}; print(t > s)      # False
s = {1,2,3}; t = {2,3,4}; print(t > s)      # False

s = {1,2}; t1 = {3,4}; t2={4,5}; print(s.union(t1,t2))  # s.union(t1, ..., tn) 또는 s|t1|...|tn -> 집합 s와 t1, ..., tn의 합집합 {1,2,3,4,5}
s = {1,2,3}; t = {3,4,5}; print(s|t)                        # {1,2,3,4,5}

s = {1,2,3}; t1 = {3,4}; t2={4,5}; print(s.intersection(t1,t2)) # s.intersection(t1,...,tn) 또는 s&t1&...&tn -> 집합 s와 t1, ..., tn의 교집합 {}
s = {1,2,3}; t = {3,4,5}; print(s|t)                               # {3}

s = {1,2,3}; t1 = {3,4}; t2={4,5}; print(s-t1-t2)   # s.difference(t1,...,tn) 또는 s-t1-...-tn -> 집합 s와 t1,...,tn의 차집합    {1,2}
s = {1,2,3}; t = {3,4,5}; print(s.difference(t))    # {1,2}

s = {1,2,3}; t = {3,4}; print(s.symmetric_difference(t))    # s.symmetric_difference(t) 또는 s ^ t -> 집합 s와 t중 어느 한 쪽에만 있는 원소들의 집합 {1,2,4}
s = {1,2,3}; t = {3,4,5}; print(s ^ t)                      # {1,2,4,5}

s = {1,2,3}; t = s.copy(); print(t) # s.copy() -> 집합 s의 얕은 복사본을 반환 {1,2,3}


s = {1,2}; t1= {3,4}; t2 = {5};     # s.update(t1,...,tn) 또는 s|=t1|...|tn -> 집합 s를 s와 집합 t1,...,tn의 합집합으로 갱신
s.update(t1,t2);                # 또는 s|=t1|t2
print(s)                            # {1,2,3,4,5}

s = {1,3}; t1 = {3,4}; t2 = {3};    # s.intersection_update(t1,...,tn) 또는 s&=t1&...&tn -> 집합 s를 s와 집합 t1,...tn의 교집합으로 갱신
s.intersection_update(t1,t2);   # 또는 s&=t1&t2
print(s)                            # {3}

s = {1,2,3}; t1 = {3,4}; t2 = {2};  # s.difference_update(t1,...,tn) 또는 s -= t1|...|tn -> 집합 s를 s와 집합 t1,...tn의 차집합으로 갱신
s.difference_update(t1,t2);     # 또는 s -= t1|t2
print(s)                            # {1}

s = {1,2,3}; t = {2,3,4}            # s.symmetric_difference_update(t) 또는 s ^= t -> 집합 s를 s와 집합 r의 대칭 차집합((s-t)|(t-s)) 으로 갱신
s.symmetric_difference_update(t)    # 또는 s ^= t
print(s)                            # {1,4}

s = {1,2,3}; x = 5; s.add(x); print(s)  # s.add(x) -> 원소 x를 집합 s에 추가 {1,2,3,5}

s = {1,2,3}; x = 2; s.remove(x); print(s)   # s.remove(x) -> 원소 x를 집합 s에서 제거. x가 없으면 KeyError 발생    {1,3}
s = {1,2,3}; x = 4; s.discard(x); print(s)  # 오류

s = {1,2,3}; x = 2; s.discard(x); print(s)  # s.discard(x) -> 원소 x가 집합 s에 소속된 경우 제거 {1,3}
s = {1,2,3}; x = 4; s.discard(x); print(s)  # {1,2,3}

s = {1,2,3}; x = s.pop(); print(x)  # x = s.pop() -> 집합 s에서 임의의 원소 제거 후 그 원소 반환. s가 빈집합인 경우 KeyError 발생     1,2,3 중 하나

s = {1,2,3}; s.clear(); print(s)    # s.clear() -> 집합 s의 모든 원소 제거   {}
#9.7------------------------------------------------------------------------------------
dict1 = {1:'bmkim', 2:'dghong', 3:'kwGang'}
#dict2 = dict(1='bmkim', 2='dghong', 3='kwGang')     # 오류 발생 책이 이상한 것 같음
dict3 = dict([(1, 'bmkim'), (2, 'dghong'), (3, 'kwGang')])
dict4 = dict({1:'bmkim', 2:'dghong', 3:'kwGang'})


#len(d) -> 딕셔너리 d의 원소의 개수를 반환

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d[key] -> 딕셔너리 d의 원소 중 키가 key인 항목의 값을 반환, 항목 중 key에 해당하는 항목이 없으면 KeyError 오류 발생
print(dict1['bmkim'])                       # 1
print(dict1['kang'])                        # KeyError

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d[key] = val -> d[key]의 값을 val로 설정
dict1['dghong'] = 5
print(dict1)                                # {'bmkim':1, 'dghong':5, 'kwGang':3}

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # del d[key] 딕셔너리 d에서 d[key]제거. 항목 중 key에 해당하는 항목이 없으면 KeyError 오류 발생
del dict1['bmkim']
print(dict1)                                # {'dghong':2, 'kwGang':3}

# key in d -> 딕셔너리 d에 키가 key인 항목이 있으면 True, 그렇지 않으면 False 반환

# key not in d -> 딕셔너리 d에 키가 key인 항목이 없으면 True, 그렇지 않으면 False 반환

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # iter(d) -> 딕셔너리 d의 키에 대한 반복자 반환
for x in iter(dict1):
    print(x, "-", dict1[x])

# d.clear() -> 딕셔너리 d의 모든 항목 제거

# t = d.copy() -> 딕셔너리 d의 얕은 복사본 반환

dict1 = dict.fromkeys([1,2,3])          # dict.fromkeys(s,v) -> 시퀀스 s가 키인 딕셔너리 생성. v는 키의 값. v가 주어지지 않으면 값은 디폴트 값인 None으로 설정
print(dict1)                            # {1:None, 2: None, 3: None}
dict2 = dict.fromkeys((1,2,3), "xx");
print(dict2)                            # {1:'xx', 2:'xx', 3:'xx'}

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.get(key, default) -> 딕셔너리 d에서 키가 ket인 항목의 값을 반환. 키가 Key인 항목이 존재하지 않을 경우는 default 값을 반환. 그리고 default 값을 주지 않으면 None이 기본 값이 됨
print(dict1.get('bmkim'))                   # 1
print(dict1.get('brkim'))                   # None
print(dict1.get('brkim', "false"))          # false

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.items() -> 딕셔너리 d의 항목들을 view 객체 형태로 반환
print(dict1.items())                        # dict_items(['bmkim',1), ('kwGang',3),('dghong',2)])

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.keys() -> 딕셔너리 d의 키들을 view 객체 형태로 반환
print(dict1.keys())                         # dict_keys(['bmkim','dghong','kwGang'])

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.pop(key,default) -> 딕셔너리 d에서 키가 key인 항목을 제거하고 그 값을 반환. 만약 키가 key인 항목이 존재하지 않으면 default를 반환하며, 이 default 값을 지정하지 않은 경우 KeyError 오류 발생
print(dict1.pop('dghong'))                  # 2
print(dict1.pop('hong',"F"))                # F
print(dict1.pop('dghong'))                  # 오류

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.popitem() 딕셔너리 d에서 임의의 항목을 제거하고, 그 항목의 키:값 쌍을 반환. d가 빈 딕셔너리인 경우 KeyError 발생
item = dict1.popitem(); print(item)         # ('bmkim',1)
print(dict1)                                # {'kwGang':3, 'dghong':2}

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.setdefault -> 딕셔너리 d에 키가 key인 항목이 존재하면 그 항목의 값을 반환하고, 존재하지 않을 경우는 ket:default 항목을 d에 추가한 후 default 값을 반환. 만약 default 값을 주지 않으면 None
val = dict1.setdefault('bmkim'); print(val) # 1
val = dict1.setdefault('mhlee'); print(val) # 4
print(dict1)                                # {'mhlee':4,'dghong':2,'bmkim':1,'kwGang':3}
val = dict1.setdefault('mhKo'); print(val)  # None
print(dict1)                                # {'mhlee':4,'mhKo':None,dghong':2,'bmkim':1,'kwGang':3}

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.update(d2) -> 딕셔너리 d2를 이용하여 갱신. d2의 항목의 키가 d에 존재하면 그 항목의 값을 d2의 값으로 갱신. 존재하지 않으면 d2 항목을 d에 추가
dict1.update({'bmkin':3})
print(dict1)                                # {'kwGang':3,'dghong':2,'bmkim':3}
dict1.update({'bmkin':4,"lee":6})
print(dict1)                                # {'kwGang':3,'dghong':2,'lee':6,'bmkim':4}

dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3} # d.values() -> 딕셔너리 d의 항목 값들을 view 객체 형태로 반환
print(dict1.values())                       # dict_values([1,3,2])


dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3}
for x in iter(dict1):
    print(x," - ", dict1[x])

list1 = ['bmkim', 'dghong', 'kwGang']   # 딕셔너리 뿐 아니라 다른 컨테이너 객체에도 반복자를 제공하는 메서드 제공
for x in iter(list1): print(x)


dict1 = {'bmkim':1, 'dghong':2, 'kwGang':3}
keys = dict1.keys()
print(keys)             # dict_keys(['bmkim','kwGang','dghong'])
values = dict1.values()
print(values)           # dict_values([1,3,2])
dict1['bmkim'] = 4
print(values)           # dict_values([4,3,2])
del dict1['bmkim']
print(keys)             # dict_keys(['dghong', 'kwGang'])