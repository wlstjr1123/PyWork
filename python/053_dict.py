# 🟦 여러개의 데이터를 담는 집합 데이터 타입들..
#1. list   :  순서있다.  중복허용,  mutable
#2. tuple  :  순서있다,  중복허용,  immutable
#3. set : 순서없다,  중복허용안함
#4. dict : key, value 쌍으로 구성,  (Python 3.7 부터 key 저장순서 유지됨)

# dict : 딕셔너리

# dictionary 데이터 타입은  key-value 쌍으로 저장되는 데이터 집합이다.

# {Key1:Value1, Key2:Value2, Key3:Value3 ...}
# "이름" = "홍길동", "생일" = "몇 월 몇 일"   과 같은 자료형 담음

# 기존의 list, tuple 등은 value 중심
# 그러나 이 또한 알고 보면 key-value 쌍으로 구성

# Python 3.7 부터는 dict 의 key 저장순서로 유지됨.  순회할때에도 저장된 순서대로 리턴됨.
# key 는 중복 안된다.

student = {'name':'최현진', 'email': 'choi@mail.com'}

print(student, type(student), len(student))

# value 접근하기
print(student['name'])
print(student.get('name'))

# 차이점: 존재하지 않는 key에 대해..
# print(student['age']) # 방법1 KeyError: 'age'
print(student.get('age')) # 방법2 None

# get()  을 사용하면 예외적인 상황에서도
# 동작 가능하게 처리 가능
# student.get(key, default) : key 값이 없으면 default 값으로 리턴
print(student.get('age', 33))

# 수정하기
student['name'] = '권지연'
print(student)

# 추가하기
student['address'] = '역삼동' # 기존에 없던 key 에 입력하면 '추가' 된다.
print(student)

# 삭제
del(student['email'])
print(student)

# CRUD : 데이터 동작 4가지
# create, read, update, delete

# 🟦 dict.update()
# 해당 key값 업데이트
# 해당 key 가 없으면 새로이 추가
result = student.update({"name": "모카"})
print(student)
print('result = ', result)

result = student.update({"age": 7})
print(student)
print('result = ', result)


# 😊 key, value의 타입
# value 는 어떠한 타입이라도 가능!
# key 는 hash 가능한 타입만 가능! (ex: int, float, str, bool, tuple..)
# hash -> 구별이 가능한 타입

my_dict = {
    1: 'haha',
    2: 'hoho',
    2: 'hehe', # key 중복불가
    "two": {
        3.14: 'pi',
        'pi': 3.14
    },
    False: [10, 20, 30],
    # ["one"]: 3.14 #TypeError: unhashable type: 'list'
    (1, 2): 'nice'
}

print(my_dict)
print(my_dict[1])
print(my_dict['two'])
print(my_dict['two'][3.14])
print(my_dict['two']['pi'])

print(my_dict[False][1])
print(my_dict[(1, 2)])

print("🟦 keys(), values(), items()")
# dict.keys() : key 들로만 구성된 iterable 객체 리턴
# dict.values() : value 들로만 구성된 iterable 객체 리턴
# dict.items() : key-value 쌍들로 구성된 iterable 객체 리턴

student = {
        "name":"최현진", 
        "email":"choi@mail.com",
        "age": 23,
        "addr" : "서울"
        }

print(student.keys())
print(list(student.keys()))

print(student.values())

print(student.items()) # key-value 쌍을 => entry

print(list(student.items())[0])
print(list(student.items())[0][0])
print(list(student.items())[0][1])

# 😊 in 연산자.
# key 에서 검색
print('name' in student)
print('서울' in student)

# ----------------------------------------
print()
print('😊 dict() 함수로 dict 생성하는 방법들.')
print(dict(a = 1, b = 2)) # keyword argument 사용
print(dict([('a', 1), ('b', 2)])) # tuple(key, value)의 list

base = (('id', 123), ('name', '먼지'))
print(dict(base, admin=True, active=False))


# 비어있는 데이터
a = []  # list
a = ""  # str
a = ()  # tuple
a = {}  # dict
a = set()   # set

# empty 데이터는 bool 변환시 False 로 변환

print(bool(100), bool(0))
print(bool("True"), bool(""))
print(bool([1, 2, 3]), bool([]))

# 	파이썬의 데이터타입들 (Datatype, 자료형)

# 	1. 정수형 : int			ex) 10, 2, 512, 256 ...
# 	2. 실수형 : float		ex) 3.14   100.0  -234.3455 ...
# 	3. 문자열 : str			ex) "Hello"  '한국'   ...
# 	4. 부울 : bool			ex) True  , False
# 	5. 리스트 : list			ex) []  [10, 20]   ['Abc', 'ddd', 'ccc']
# 	6. 튜플 : tuple			ex) ()   (10, 20)  ('aaa', 'bbb', 'ccc')
# 	7. 딕셔너리 : dictionary  ex) {}   {'name':'pey', 'age': 10]
#   8. 세트 : set             ex) {}   {10, 20, 30}
# 	9. None





print('\n' * 5, '🟦 프로그램 종료')