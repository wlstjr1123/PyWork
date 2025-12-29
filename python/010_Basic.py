print('안녕하세요 파이썬')
print(1000)
print(55 - 31)
print(3.14 * 1.1)
print(10 / 3)

# 주석 (comment)
# 프로그램의 실행과는 관계 없이
# 코드에 메모등을 남길때 사용

# 1. 한줄 주석:  line comment)
#    '#' 으로 시작
#    '#' 우측부터의 한 줄은 '주석'으로 처리

# 2. 블럭 주석
"""
 이 안의 내용들은
 주석처리 됨. 
"""

print("😊 숫자 (정수, 실수) 데이터")
# 숫자 (정수, 실수) 데이터
# 소숫점이 없으면 '정수' (int : integer)
# 소숫점이 있으면 '실수' (float)  
# 컴퓨터 프로그래밍에서는 실수를 floating point number 라 함

print(10) # 정수 int
print(10.0) # 실수 float

print(10.) # 10.0
print(.1) # 0.1
print(10 - 2 * 4)
print((10 - 2) * 4)
print((10 - 2) * 4)

print(4 * 5) # 정수와 정수끼리 연산결과는 정수
print(4 * 5.0) # 실수와의 연산결과는 실수.

print(4 / 2) # 나눗셈 연산결과는 언제나 실수.

# 나눗셈 후 소수점 이하를 버리는 연산자 :  // (floordiv)
# 정수 끼리 딱 떨어지는 결과에 대해서는 정수로 결과가 나옴
# 나눗셈 후 소숫점 이하 버리는 연산자
print(4 // 2)
print(4 // 2.0)
print(3.4 / 1.1)
print(3.4 // 1.1)

# print(5 / 0) # 0으로 나누면 에러
print('실행될까요?')

# 나머지 연산자 %
print(13 % 3) # 13 - 3 * 4 + 1
print(12.5 % 4.1) # 12.5 = 4.1 * 3 + 0.2
    # 컴퓨터의 실수 계산 결과는
    # 항상 오차가 있다.

print(12.5 % 4.1 == 0.2)

# TODO

# 제곱연산자 **
print(2 ** 4)
print(-3 ** 3)
print(2 ** -1)
print(2 ** -2)
print(2 ** (1/2))
print(27 ** (1/3))

#math 모듈 사용
import math
print(math.sqrt(2))

#----------------------------------
# 🟦 문자열 타입 : str (string)
# 문자열 리터럴 만드는 방법
# 1. 쌍따옴표 (double quotation)
# 2. 홀따옴표 (single quotation)
# 3. 쌍따옴표3개
# 4. 홀따옴표3개
# 그밖에
#   f-string
#   r-string
#   b-string
#   ..

print("😊 문자열 str 데이터")
print("Python is fun")
print('Python is fun')
print("""Life is too short, You need python""")
print('''Life is too short, You need python''')

# She's gone
# print('She's gone')
print("She's gone")
print('He says "Hi!"')
print('''He says "It's OK!"''')

# 문자열 연결(concatenate) 연산 +
print('hello' + 'python')
print('hello' + ' ' + 'AI')
# print(12 + 'monkeys') # ★ 절대로 문자 + 숫자 연산 불가

# 문자열 반복 연산 *
print('😊' * 20)

# 문자열 길이 len() 함수 (문자열 안의 문자 개수)¶
# len(문자열)
# length
print(len('파이썬'))
print(len('hello python')) # 공백도 하나의 문자다!

# 자동 접합 (concat) # 인접해 있으면 그냥 자동으로 붙는다
print('hello' '로켓')

print('hello ' \
'good morning')

#🟦  bool 타입
# True (참) 혹은 False (거짓) 값만 갖는 논리 타입 
print('😊 bool 타입')
print(True)
print(False)

print(20 > 10) # > 비교연산의 결과는 bool 값

# 비교연산자, 논리연산자 의 결과는 bool 타입니다
# 비교연산자 : == (같다),  != (다르다),  >, >=, <, <=
# 논리연산자 : and, or, not
print(20 > 10) # > 비교연산의 결과는 bool 값
print(10 > 10)
print(10 >= 10)

print(10 * 2 == 10) # F
print(10 * 2 != 10) # T
print(10 / 2 == 5)  # T 5.0 == 5
print(2.1 + 0.2 == 2.3) # ★실수연산결과는 정확하지 않다.  절대 == 비교연산 하지 말자
print(2.1 + 0.2)

#─────────────────────────────────────
# 🟦 None 타입
# 아무런 값도 없는 데이터

print("😊 None 타입")

print(None)

#─────────────────────────────────────
# 🟦 type() 함수
# 사용법 type( 타입을 알고자 하는 값/변수/식 )

print("😊 type() 함수")

print(type(10))
print(type(10.0))
print(type("10.0"))
print(type(False))
print(type(None))


# Indentation (들여쓰기)
# 파이썬 코드는 들여쓰기 '열' 맞추어야 한다.
"""
print(100)
 print(200) IndentationError: unexpected indent
print(300)
"""

print(100)
print(200)
print(300)