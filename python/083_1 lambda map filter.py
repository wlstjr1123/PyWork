# 가령 다음과 같은 기능을 하는 함수들를 만드려고 한다

#      (입력)        (리턴)
# 1. [1, 2, 3] => [1, 4, 9]        <-- 제곱을 하는 함수

# 2. [-1, 2, -3] => [1, 2, 3]      <--  절대값을 구하는 함수


# 즉, 집합데이터형을 입력 받아서 '각 원소'들에게 '무언가 적용' 한 결과를 만드는 함수!!

def get_square_list(numbers):
    result = []

    for number in numbers:
        result.append(number ** 2)

    return result

print(get_square_list([3, 4, -6]))

def get_absolute_list(numbers):
    result = []
    for number in numbers:
        result.append(abs(number))

    return result

print(get_absolute_list([3, -4, 6])) # [3, 4, 6]

# 함수도 데이터 타입이다.
print(type(get_absolute_list))

# 함수도 변수에 대입, 매개변수 전달, 리턴값 받을수 있다.
#        list, tuple 등의 원소가 될수 있다.
a = get_absolute_list # a 도 함수도
print(a([-4, -5, 10])) # a 도 호출 가능!

func_list = [get_absolute_list, get_square_list]

print(func_list[0]([-44, -55, 100]))

def square(x):
    return x ** 2

def absolute(x):return x if x > 0 else -x

# 함수를 매개변수로 받는 함수
def apply_func_to_list(numbers, func):
   """  result = []

    for number in numbers:
        result.append(func(number)) # 매개변수 받은 함수 호출 (이런 동작을 callback 이라고도 한다.) 
    """
   return [func (number) for number in numbers]

print(apply_func_to_list([3, -2, 7], square))
print(apply_func_to_list([3, -2, 7], absolute))

# ──────────────────────────────────────────
# 🟦 람다 (lambda)
# '이름이 없는(익명)' inline 함수 정의
#
# 구문: lambda [parameters]: expression

print(lambda x: x * 2)
a = lambda x: x * 2
print(a(10), a(20), a(100))

a = lambda : print('모카') # 매개변수 없음
print(a())

a = lambda x, y : x + y # 매개변수 두개
print(a(10, 20), a('로켓', '두부'))

print((lambda x, y : x + y)(11, 22)) # lambda 정의하자마자 호출

# 간단한 함수들을 lambda 로 만들어서
# 함수호출시 필요할때 전달해주는 형태로 많이 사용한다
print(apply_func_to_list([3, -2, 7], lambda x: x ** 2))
print(apply_func_to_list([3, -2, 7], lambda x: x if x >= 0 else -x))

# 파이썬은 lambda 에 여러줄 불가.


# ──────────────────────────────────────────
# map(), filter(), reduce() 등에서 lambda 활용 많이 함.
# map: N -> N  (N개의 입력을 받아 '어떠한 동작을' 적용하여 N개의 결괏값을 생성)
# filter: N -> N' (N' <= N)
# reduce: N -> 1



# ──────────────────────────────────────────
# 🟦 map() 함수 N개 => N개
print('\n😊 map() 함수 N개 => N개')
# '집합데이터' 에 ~~한 동작/연산을 수행/적용하는 함수' 를 세트로 주어
# 일괄 처리 할수 있다
# 파이썬에는 이와 같은 일을 처리하는 함수가 있다.
# 바로 map() 이다

# 구문
#  map(함수, iterable 데이터)     #<-- 이때 data 는 iterable 해야 한다

#  map() 결과 리턴값은 'map객체' 이고 이 또한 iterable 하다!

m = map(square, [1, 2, 3]) # => map 객체 리턴
print(m) # map 객체. iterable

print(list(m)) # list로 변환

print(list(map(square, [1, 2, 3, 4])))
print(list(map(absolute, [1, -2, 3, -4])))

print()

print(list(map(lambda x: x ** 2, [1, 2, 3, 4])))
print(list(map(lambda x: x if x >= 0 else -x, [1, -2, 3, -4])))

# [3, 2, -4] ---> [-9, -4, -16]
print(list(map(lambda x: -(x ** 2), [1, 2, 3, 4])))

print(list(map(
    lambda x: -x , 
    map(lambda x: x ** 2, [3, 2, -4])
)))

# 응용
# CSV 파일 데이터의 형태에서
data = """height,weight,label
140,45,normal
145,72,fat
150,61,fat
137,56,fat
192,48,thin
175,77,fat"""  
print(data)


# 아래와 같은 리스트로 만들기
# [[140.0, 45.0, 'normal'],
#  [145.0, 72.0, 'fat'],
#  [150.0, 61.0, 'fat'],
#  [137.0, 56.0, 'fat'],
#  [192.0, 48.0, 'thin'],
#  [175.0, 77.0, 'fat']]

# while, for, if 안씁니다
# cond expr 사용 가능.  map 활용

print('-' * 10)
print()
lines = data.split('\n')
print(lines)

print(lines[1])
print(lines[1].split(','))
# 입력데이터에서 '숫자'이면 float 로 , 아니면 그대로
# ['134', '43', 'fat']  => [134.0, 43.0 'fat']

to_num = lambda n: float(n) if n.isdigit() else n

print(list(map(to_num, ['140', '45', 'normal'])))

# '140,45,normal' -> [140.0, 45.0, 'normal']
to_cols = lambda line: list(map(to_num , line.split(',')))

print(to_cols('140,45,normal'))

print(list(map(to_cols, lines))[1:])

print('-' * 20)

lines = data.split('\n')
to_num = lambda n: float(n) if n.isdigit() else n
to_cols = lambda line: list(map(to_num , line.split(',')))
# print(lines.split(','))
print(list(map(to_cols, lines))[1:])


# ──────────────────────────────────────────
# 🟦 filter() : N => N' (N' <= N)
# 구문 : filter(function, iterable)

# filter에 인자로 사용되는 function은 처리되는 각각의 요소에 대해 참/거짓 값을 반환합니다.
# '참'을 반환하면 그 요소는 남게 되고, '거짓'을 반환하면 그 요소는 제거 됩니다

# filter() 결과는 filter 객체  (이또한 iterable 하다)

def multiple3(x):
    return x % 3 == 0

print(multiple3(8), multiple3(9))

print(list(filter(multiple3, [3, 7, 9])))

# 입력: [3,    7,    9]
#       ↓      ↓    ↓
# 적용:   multiple3()
#       ↓      ↓    ↓
#       T      F    T
#       ↓           ↓
# 결과: [3,         9]

print(list(filter(lambda x: x % 3 == 0, [3, 7, 9])))

data = [1, -2, 3, -4, 5]

print(list(map(lambda x: x > 0, data)))
print(list(filter(lambda x: x > 0, data)))

# 도전
dataset = [1, -2, 3, -4, 5]

# 양수인 숫자들을 제곱한 결과  => [1, 9, 25]

# 1) lambda, map, filter 로도 만들어 보자
# 2) list comprehension 으로도 도전해보자
print(list(map(lambda x: x ** 2, 
        list(filter(lambda x: x > 0, dataset))))
)
print([i ** 2 for i in dataset if i > 0])






print('\n' * 5, '🟨 프로그램 종료')