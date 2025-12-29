# 🟦 여러개의 데이터를 담는 집합 데이터 타입들..
#1. list   :  순서있다.  중복허용,  mutable
#2. tuple  :  순서있다,  중복허용,  immutable
#3. set : 순서없다,  중복허용안함
#4. dict : key, value 쌍으로 구성,  (Python 3.7 부터 key 저장순서 유지됨)

# () <- 괄호
# {} <- brace
# [] <- bracket
# <> <- angle bracket

"""
🟦 list

# list 는   [   ]  으로 만든다
# 데이터(원소) 들은 , 콤마로 구분한다
# 각 데이터(원소) 들은 어떠한 타입도 가능하다
"""

animals = ['dog', 'cat', 'bird', 'fish']

print(animals)
print(type(animals))

animals = [
    'dog', 
    'cat', 
    'bird', 
    'fish',   # 마지막 원소 뒤에 콤마 붙여도 ok
    ]

# 인덱싱 (index)
# 'list 는 순서가 있다'
print(animals[0]) # index. 첫번쨰 원소는 0부터 시작 (0-base index)
print(type(animals[0])) # 원소의 타입

# print(animals[4]) # IndexError: list index out of range

# 음수 인덱싱 지원
print(animals[-1])

# 원소 변경 (mutable 하다)
print(animals)
animals[2] = 'Mocca'
print(animals)

# len() 함수 : list 원소의 개수
print(len(animals))
print(len('hello'))

# 데이터 중복 허용
fruits = ["apple", 'banana', 'apple', 'kiwi']
print(fruits)

# 비어있는 empty 리스트
data = []
print(data, len(data), type(data))

print("🟦 슬라이싱(slicing)")
# 일부분 추출.
# slice 연산자 [:] 사용 (aka 범위 연산자, slice 연산자, colon 연산자)
# step 값 사용가능

colors = ['red', 'orange', 'blue', 'green', 'white', 'black']

print(colors)

print(colors[0:3]) # 0부터 3 전까지 slice
print(colors[1:4])
print(colors[:2]) # 처음부터 2 전까지
print(colors[:]) # 전체 slice
print(colors[2:]) # 2부터 끝까지


# step 값
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(my_list[1:7])
print(my_list[1:7:2]) # step 2, 건너 뛰는 값
print(my_list[3::3])
print(my_list[::])
print(my_list[::2])
print(my_list[5:0])
print(my_list[5:0:-1]) # 5부터 0 전까지 -1 step
print(my_list[::-1]) # 역순, 뒤짚기

# 🟦 append() :  데이터 (원소) 추가 , 리스트 뒤에 
#  ※ list 는 mutable 하기 때문에 가능
print(animals)
animals.append('tiger') # 원본 animals 에 변화 발생
print(animals)

# 😊 원소 삭제: del()
del(animals[1])
print('삭제후', animals)
del(animals[2:])
print('삭제후', animals)

# 😊 list 연산 +, *
print(colors)

print(animals + colors) # list + list => list

print(animals * 3)

# +, *은 원본 변화시키지 않는다.
print(animals)
print(colors)

# 😊 extend(iterable)
# + 연산보다 좋은 성능.
animals = ["dog", "dog", "cat", "bird"]
colors = ["white", "blue", "red"]
animals.extend(colors) # animals에 colors의 원소들 추가 (원본 변경)
print(animals)

# animals.extend(100)

print('\n😊 1차원 리스트')
# 인덱스를 하나만 사용하는 리스트
print(colors[0]) # colors는 1차원 list다

print('\n😊 다차원 리스트')
# 인덱스를 여러개 사용하는 리스트
# 리스트의 원소가 리스트!

# 리스트의 원소는 '어떠한 타입' 도 가능 .  심지어 '리스트'도 원소로 가질수 있다!
my_list = [100, 200, 'John', 0.29, False, None]

data = [
    [1, 2, 3],
    [10, 20, 30],
    [40, 50, 60]
]

print(data)
print(len(data))
print(data[0]) # 원소가 list
print(data[1])
print(data[2])

print(data[0][1]) # 2차원 list는 [][] 인덱스 2개 사용.
print(data[2][2]) # 60
print(data[-1][-1])

# data  --> 2차원 list
# data[0]  --> 1차원 list
# data[0][0]  --> 0차원, scalar 값


# ※ 인덱싱을 한다는 것은 차원 -1 축소 발생


# 2차원 리스트의 원소는 1차원 리스트
# 3 ..           ..   2 ..
# 99 ..          ..   98 ..
# n 차원 리스트의 원소는 n-1 차원 리스트

# 인덱스 불가능한 객체에 [] 붙이면 에러
# TypeError: 'int' object is not subscriptable
num = 100
# print(num[0])

# 다차원 배열에서 아래과 같은 slicing 가능
# ↓ 이런한 2차원 list 를 3 x 5 행렬(matrix)이라고도 함
data = [
    [1, 2, 3, 4, 5],
    [10, 20, 30, 40, 50],
    [11, 22, 33, 44, 55]
]

print(data)
print(data[1:2]) # slicing 결과는 차원변화 없다.

print(data[1][:3])

print('\nlist 에 데이터(들) 삽입하기')
animals = ["dog", "dog", "cat", "bird"]
# cat 의 위치에 ["shark", "fish"] 추가 하여 ['dog', 'dog', 'shark', 'fish', 'bird']  ← 이렇게 만들고 싶다면?

animals[2] = ['shark', 'fish']
print(animals)

# 방법1: slicing 사용
animals = ["dog", "dog", "cat", "bird"]

# slicing 결과에 대입하게 되면!
animals[2:3] = ['shark', 'fish']
print(animals)

# fish, bird 위치에 'bear', 'cat'
animals[3:] = ['bear', 'cat']
print(animals)

# 'bear', 'cat' 사이에 삽입
animals[4:4] = ['먼지', '샤트룩스']
print(animals)

# 방법2: insert() 사용
animals.insert(2, 'bird')
print(animals)

# ----------------
# .index(value): 값으로 인덱스 찾기
print(animals.index('shark'))
print(animals.index('dog')) # 먼저 발견한 인덱스

# ------------------------
# 😊 .remove(원소)
animals.remove('샤트룩스')
print('remove() 후', animals)

# animals.remove('샤트룩스') # 없는 값 삭제하려 하면 에러.


# ----------------------------
# 😊 .sort()
# 리스트 정렬

print(animals)
result = animals.sort() # 오름차순 정렬, 원본변화 있다.
print('정렬후', animals)
print(result)

animals.sort(reverse=True)
print('정렬후', animals)

# -------------------------------
# 😊 .reverse() 뒤짚기

animals = ["dog", "shark", "cat", "bird"]
result = animals.reverse()
print('reverse 후', animals)
print('result = ', result)

# 원본을 변화시키는 동작을 하는 함수의 결과는 거의 None

animals = ["dog", "shark", "cat", "bird"]
animals[::-1] # 원본 변화 없다.
print('원본은?', animals)


# --------------------------------
# sorted() 함수 와 list
data = ["b", "g", "a", "d", "f", "c", "h", "e"]
result = sorted(data) # 원본 변화 없다.
print('정렬후 data=', data)
print('result = ', result)


# -----------------------------------------
# in 연산자
print('dog' in animals)
print('dog' not in animals)
print('fish' in animals)
print('fish' not in animals)

print('\n\n😊 str 의 indexm slice, in')
# str 도 list 와 마찬가지로 iterable 한 객체다.

my_str = "hello python"
print(my_str)
print(my_str[0])
print(my_str[1])
print(my_str[-1])
print(my_str[-4])

print(my_str[2:8])
print(my_str[::2])
print(my_str[::-1])

print("p" in my_str)
print("x" in my_str)
print("th" in my_str)

# str 은 immutable 하다!
# TypeError: 'str' object does not support item assignment
# my_str[0] = 'y'

# -----------------------------------
# 😊 list 와 str

# str.join(list):  list -> 하나의  str
# 이때 list 는 str 들을 담고 있어야 함.

data = ["2025", "09", "01"]
result = "-".join(data)
print(result)

# str.split() :str -> list 로 쪼갬
print(result.split('-'))

print('12:29:34'.split(":"))

# split() 에 매개변수 없이 사용하면 공백 기준으로 문자열 쪼개짐
# 공백 : 띄어쓰기, 탭, 줄바꿈...
my_str = "hello python 2025"
print(my_str.split())

my_str = "    hello     python     2025    "
print(my_str.split())

# ※ 위와 같이 특정 문자열을 기준으로 동작할때
#  그러한 역할을 하는 문자열을 delimiter 라고 한다.

# ----------------------------------
# 형변환함수 list(str) str -> list

print(list("animals"))

# 실습
# "animals"  문자열을 -->  "a-n-i-m-a-l-s"  문자열로 바꾸어 보자

my_str = 'animals'
print("-".join(list(my_str)))
print("-".join(my_str))




print('\n' * 5, '🟦 프로그램 종료')