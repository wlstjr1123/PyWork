# 🟦 여러개의 데이터를 담는 집합 데이터 타입들..
#1. list   :  순서있다.  중복허용,  mutable
#2. tuple  :  순서있다,  중복허용,  immutable
#3. set : 순서없다,  중복허용안함
#4. dict : key, value 쌍으로 구성,  (Python 3.7 부터 key 저장순서 유지됨)

# tuple 튜플 데이터 타입
# 콤마 ,  로 구분된 집합 데이터 타입

animals = ('dog', 'dog', 'cat', 'bird')
print(animals)
print(type(animals))
print(len(animals))


animals = '모카', '로켓', '먼지', '두부'
print(animals)
print(type(animals))
print(len(animals))

# 원소 '하나' 짜리 tuple
# 반드시 원소뒤에 콤마 하나 붙여주기!
animals = ('dog') # <-- 이건 tuple이 아니라 그냥 문자열에 괄호 친것뿐...
print(type(animals), animals, len(animals))

animals = ('dog',)
print(type(animals), animals, len(animals))


# index, slice는 동일
animals = '모카', '로켓', '먼지', '두부', '누렁이'
print(animals[0])
print(animals[1:3])

# tuple 은 immutable(불변) 하다
# animals[0] = 'Mocca'
# animals.append('Mocca') # <-- 내용 변경하는 어떠한 동작도 없다.


# + 연산자
print(animals + ('Mocca',))
print(animals)

animals = animals + ('Mocca',)
print(animals)

# tuple 은 언제 사용하나?
# 1. 변경되지 말아야 할 데이터들
# 2. 복수의 값 '전달' 목적으로. 

print("\n\n😊 Assignment Unpacking")
# 대입연산자와 iterable 을 사용하여 여러 개의 변수에 대입 가능 (이를 Assignment unpacking 이라 함)

a, b, c, d = 1, 2, 3, 4 # tuple 도 iterable
print(a, b, c, d)

a, b, c, d = [1, 2, 3, 4]
print(a, b, c, d)

a, b, c, d = "모카로켓"
print(a, b, c, d)

# a, d, c = 1, 2, 3, 4 # ValueError: too many values to unpack (expected 3)

# 직사각형의 가로(width), 세로(height)를 담은 리스트
rec = [100, 200]
width = rec[0]
height = rec[1]

width, height = rec
print(f'width = {width}, height = {height}')

# starred expression 사용 하면 unpack 되는 값들보다 적은수의 변수들로도 받아낼수 있다.
a, *b, c = 1, 2, 3, 4
print('a=', a)
print('b=', b)
print('c=', c)

a, b, *c = 1, 2, 3, 4
print('a=', a)
print('b=', b)
print('c=', c)

*a, b, c = 1, 2, 3, 4
print('a=', a)
print('b=', b)
print('c=', c)

# *a, b, *c = 1, 2, 3, 4 # SyntaxError: multiple starred expressions in assignment

# unpack 하여 받아내기만 하고 사용하지 않을 변수는
# 관레적으로 '_' 로 선언
_, a, _, b = 1, 2, 3, 4
print('a=', a)
print('b=', b)

# walrus 연산자 사용  (Python 3.8 이상)
# 파이썬에서 Walrus 연산자 (:=)는 "대입 표현식 (assignment expression)"을 의미하며, 파이썬 3.8부터 도입됨. 
# 이는 변수를 할당하면서 동시에 해당 값을 표현식 안에서 사용할 수 있도록 해줍니다.
a, b, c, d = 3, 5, 7, 9
my_list = [a, b, c, d]
print(my_list)

my_list = [a:=3, b:=5, c:=7, d:=9]
print(my_list)
print(a, b, c, d)

x = y = z = 200
print(x, y, z)

# print(k = 500) # 에러
print(k := 500)

# -----------------------------------------------
print('-' * 20)

# .count()
my_list = [10, 20, 30, 10, 10, 10, 20, 20]
print(my_list.count(10))

my_tuple = 10, 20, 30, 10, 10, 10, 20, 20
print(my_tuple.count(10))

my_str = "aaabbbbbaabbcccaabbaabccaabacaa"
print(my_str.count('b'))
print('\n' * 5, '🟦 프로그램 종료')