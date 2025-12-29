# 제어문 (Control)
#     프로그램의 기본 흐름 변경
#   1. 조건문 Conditional
#       - if

#   2. 순환문 Loop
#       - for, while


# 🟦 조건문 Conditional
# 조건문 (if ~ elif ~ else)


# if 조건식:
#    참일때 수행 구문 블록  (블록이란 문장들의 집합)


# if 조건식:
#    참일때 수행 구문 블록
# else:
#    거짓일때 수행 구문 블록


# if 조건식1:
#    조건식1 참일때 수행 구문 블록
# elif 조건식2:
#    조건식2 참일때 수행 구문 블록
# elif 조건식3:
#    조건식3 참일때 수행 구문 블록
# else:
#    어떤 조건식도 거짓일때 수행 구문 블록


# 각 블록은 반드시 동일한 인덴트로 작성되어야 한다

# 조건식에는 비교연산자와 논리연산자 등을 잘 활용해야 한다
# 비교연산자 <, >, ==, !=, >=, <=
# 논리연산자 and, or, not

a = -1

if a > 0:
    # 조건식이 '참' 일때 수행하는 블럭
    print('변수 a의 값은')
    print(a, '는 양수입니다.')

print('if 종료')

print('-' * 20)

a = 8
if a % 2 == 0:
    print(f'{a} 는 짝수입니다.')
else:
    print(f'{a} 는 홀수입니다.')


print('if~else 종료')

# ---------------------------------------------------------
# 중첩 if 문 사용

# 주어진 숫자가 
# 홀수 이면 "홀수입니다" 라고 출력하고
#     3의 배수이면 "3의 배수입니다" 라고 출력해주고
#     3의 배수가 아니면 "홀수이지만 3의 배수는 아닙니다" 라고 출력

# 짝수 이면 "짝수입니다" 라고 출력하고
#     6의 배수면 "6의 배수입니다" 라고 출력하고
#     6의 배수가 아니면 "짝수이지만 6의 배수는 아닙니다" 라고 출력

#  예]
#  7 의 경우

#  출력]
#  홀수입니다
#  홀수이지만 3의 배수는 아닙니다

print('중첩 if 문')
n = 5

if n % 2 == 0:
    print("짝수입니다")

    if n % 6 == 0:
        print('6의 배수입니다')
    else:
        print('짝수이지만 6의 배수는 아닙니다')
else:
    print('홀수입니다')

    if n % 3 == 0:
        print('3의 배수입니다')
    else:
        print('홀수이지만 3의 배수는 아닙니다')

# 🟦 조건식에 사용가능한 비교연산자, 논리연산자
# 비교연산자 : >, >=, <, <=, !=, ==
# 논리연산자 : and, or, not, ^ (xor)
# 위 연산자들의 결과값은 항상 True / False
#      and : 둘다 '참' 일때 '참'
#      or : 둘중 하나만 '참' 이면 '참'
#      not : 참 -> 거짓, 거짓 -> 참
#      ^ : eXclusive OR (XOR, 배타적 논리합)
#          같으면 거짓, 다르면 참 

print('\n😊 비교연산자, 논리연산자')
d = 10
result = d > 2  # T
result = d > 10 # F
result = d <= 100 # T
result = d == 100 # F
result = d == 100 / 10 # T
result = d != 10 # F

result = d % 2 == 0 and d % 3 == 0 # F
result = d % 2 == 0 or d % 3 == 0 # T
result = (d % 2 == 0) ^ (d % 3 == 0) # T

result = not (d % 2 == 0) # F
result = not (d % 3 == 0) # T


if result:
    print(result, '참입니다')
else:
    print(result, '거짓 입니다')


print('\n😊 chaining')
# 주어진 점수가  0 <= ~ <= 100 범위인가?

score = 93

if 0 <= score and score <= 100:
    print(score, '는 유효한 점수입니다')
else:
    print(score, '는 유효한 점수가 아닙니다')

# 파이썬은 범위값 표현 가능?
score = -3

if 0 <= score <= 100: # 0 <= score and score <= 100
    print(score, '는 유효한 점수입니다')
else:
    print(score, '는 유효한 점수가 아닙니다')

# java, javascript, C# 등 일반적인 언어에서는
# false == true == false 의 결과는 true 였다...
# 그런데...
print(False == True == False)
print((False == True) == False)

print('\nPython 에는 switch 문 없다.')

day = 0

result = ""

if day == 0:
  result = '월요일'
elif day == 1:
  result = '화요일'
elif day == 2:
  result = '수요일'

print(result)

print('-' * 20)

day = 4
weekday = {
    0: '월요일',
    1: '화욜일',
    2: '수요일',
}

# result = weekday[day]
print(result)
print(weekday.get(day, '목요일'))

day = 2
result = weekday = {
    0: '월요일',
    1: '화욜일',
    2: '수요일',
}[day]

print(result)

# ----------------------------------
print('\n 조건식의 "참" "거짓" 판정')

# 조건문,  순환문 등에 사용되는  '조건식' 은 참, 거짓이 판정되어야 하는데
# 파이썬에서는 bool 타입 외에도 조건식에서 참, 거짓 판정이 된다.

#           │     참     │   거짓
# ───────────────────
# bool 타입 :     True         False
# 숫자 타입 :  0 아닌 숫자      0
# str  타입 :      "abc"        ""   빈문자열
# list 타입 :    [1, 2, 3]      []
# tuple 타입 :   (1, 2, 3)      ()
# dict 타입 :    {"name":"john"}    {}

# None 타입 :   무조건 거짓

result = 0.1
result = -100
result = 0 # F
result = 0.0 # F
result = "" # F
result = " " # T
result = not " " # F not 연산 결과는 bool 타입
result = bool(" ") # T
result = [1, 2, 3] # T
result = [] # F
result = (1, 2) # T
result = (0) # F <- 숫자 0
result = (0,) # T
result = {"name": "야옹이"} # T
result = {} # F
result = None # F

if result:
    print("참", type(result), result)
else:
    print("거짓", type(result), result)

print(2.1 + 0.2 - 2.3)
print(bool(2.1 + 0.2 - 2.3)) # 실수연산은 오차가 발생할수 있다!

print('-' * 20)
print('\n 😊SCE: Short-circuit evaluation')
#  SCE : Short-circuit evaluation
# 논리연산자 and, or 의 결과

#논리 연산자 and, or 표현식과의 관계
#참, 거짓 판정에 이어 논리연산자의 결과는 
# expression 값이 된다.
# 이를 short-circuit evalutaiton (SCE) 혹은 
# lazy evalutation 이라 한다

# or 
# 왼쪽이 참인 경우 '왼쪽' 수행결과값 리턴
# 왼쪽이 거짓인 경우 '오른쪽' 수행결과값 리턴

# and 
# 왼쪽이 참인 경우 '오른쪽' 수행결과값 리턴
# 왼쪽이 거짓인 경우 '왼쪽' 수행결과값 리턴

# 논리연산자 and, or의 결과
result = True or False # True 왼쪽 결과
result = False or True # True 오른쪽 결과

result = True and False # False 오른쪽 결과
result = False and True # False 왼쪽 결과
result = True and True # True 오른쪽 결과

result = 0 or 100
result = "hello" or "Python" # Hello 왼쪽값
result = "hello" and "Python" # Python

if result:
    print("참", type(result), result)
else:
    print("거짓", type(result), result)

# ---------------------------
# ↓ 많이 보게 될 표현 (간단한 조건문 대체.)
n = 9

(n % 5 == 0) and print(n, "은 5의 배수입니다")

(n % 5 == 0) or print(n, "은 5의 배수가 아닙니다")

print('AAA') and print('BBB')
print('*' * 10)
result = print('AAA') or print('BBB')
print(result)

# 원본을 변화시키는 함수(메소드)는 대부분 None 을 리턴하고, 
# 이렇게 변화된 원본을 수식에서 그대로 리턴하고자 할때 SCE 활용 함

# dict.update(), list.append(), list.extend(), list.insert()  list.remove()
a = {'name': '이브'}
return_value = a.update({'gender': 'was he'}) or a
print(return_value)

a = ['루비 짱~']
return_value = a.append(' 하이~! ') or a
print(return_value)

return_value = a.extend(['나니가', '스키?']) or a
print(return_value)

return_value = a.insert(1, '아유무 짱') or a
print(return_value)

x, data = 10, [10, 20, 30]

if x in data:
    print(x, "in", data, " <- 참입니다")
else:
    print(x, "in", data, " <- 거짓입니다")
    
if x not in data:
    print(x, "not in", data, " <- 참입니다")
else:
    print(x, "not in", data, " <- 거짓입니다")

print('\n🟦 타입확인 is 연산')
# 명심: 파이썬의 모든 타입은 결국 객체다.
# 즉, 특정 변수나 값이 어떤 타입(어떤 객체)인지 확인하여 True / False 판별하는 키워드 is

a = 10.0

if type(a) is int:
    print(a, '는 int 타입입니다.')
else:
    print(a, '는 int 타입이 아닙니다.')

print('\n🟦 pass 키워드')
# 아무것도 안하는 블럭에는 꼭 명시!

pocket = ['paper', 'coin', 'cellphone']

if 'coin' in pocket:
    # 아무것도 안함
    pass # 아무문장도 없는 블럭이라면 pass 를 명시해주어야 한다.
else:
    print('카드를 꺼내세요')

# pass 대신 ... (Ellipsis) 사용해도 된다
if 'coin' in pocket:
    ...
else:
    print('카드를 꺼내세요')

# 수행블럭의 문장이 하나라면 : (콜롬) 다음에 한줄로 문장 작성해도 된다
print("\n😊 수행블럭의 문장이 하나")
if 10 in (10, 20, 30): 
    print("있습니다")
else: 
    print("없습니다")

if 10 in (10, 20, 30): print("있습니다")
else: print("없습니다")

print('\n🟦 Conditional expressions')
# Conditional expressions
# aka삼항연산자 (ternary operator)

# 구문 (참일때의 값) if (조건식) else (거짓일때의 값)

# https://docs.python.org/3/reference/expressions.html#conditional-expressions

n = -3
result = "양수" if n >= 0 else "음수"
print(result)

# 음수/ 양수 / 0 을 구분하기위한 다중분기.

n = 0
result = "양수" if n > 0 else ("음수" if n < 0 else '0')
print(result)

# 두 숫자가의 차 (difference)

a = 72
b = 54

diff = (a - b) if a > b else (b - a)
print(diff)

# ------------------------------------------------------
# 파이썬은 for while if 블럭 안에 선언한 것들을 블럭 밖에서 사용 가능!


# for, while, if 등 제어문 블럭 => 함수 전체 또는 전역 scope
# def, lambda, class  =>  새로운 scope 생성

if 'a' in 'abc':
    zz = 'a' * 2 # zz 는 if 블럭 안에서 선언되었다.
    print(zz)

print('-' * 20)
print(zz) # if 블럭 바깥에서도 사용할수 있다!?!??



print('\n' * 5, '🟨 프로그램 종료')