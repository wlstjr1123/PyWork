# 🟦 변수(variable) 은 데이터를 담아두는 공간
# 이름을 정해서 담아둔다.  이 이름을 변수이름 (variable name) 이라한다
# 변수의 데이터는 언제든지 변경할수 있다. (변할수 있다!)


# 변수 사용법
#    변수명 = 값


# 이와 같이 = 연산자를 사용하여 변수에 값을 저장하는 것을 대입(assign 한다 라고 하며
# = 을 대입연산자 (assignment operator) 라고 한다


# ★★프로그래머는 변수에 어떠한 타입의 어떠한 값이 담겨 있는지 놓치면 안된다!   타입! 값!


# 변수명은 대소문자 구분한다

a = 10 # a 라는 변수에 정수 int값 10을 대입 (변수 a 생성)
print(a)
print(type(a))

a = 20.3 # a 라는 변수에 float값 20.3을 대입 (변수 a 값 변경)
print('a=', a)
print(type(a))

b = 5
print('b=', b)
print('a + b', a + b)

# NameError : 선언한적 없는 변수 사용 불가
# print(c) # NameError: name 'c' is not defined

# print(A) : 변수명은 대소문자 구분한다. case-sensitive

print(100, 200, 300)
print(a, b, a + b, a - b)

# 🟦 형변환 함수
# int(), float(), str(), bool() ....

my_name = "김만두"

print('제 이름은', my_name, '입니다')
print('제 이름은 ' +  my_name + ' 입니다')

age = 10

print('제 나이는', age, '살 입니다')
# print('제 나이는 ' + age + ' 살 입니다.') # 에러

# 형변환 함수 를 사용하면 숫자->문자, 혹은 문자 -> 숫자 타입
print('제 나이는 ' + str(age) + ' 살 입니다.')

# age 10 => "10"

num = "100"
# print(num + 2) # 에러
print(int(num) + 2)
# int(num): "100" -> 100

# int('모카') # 정수 변환 불가 값 -> 에러

print(3.14, int(3.14)) # 실수 -> 정수 변환.  소숫점 이하 제거

# print(int("3.14")) # 에러

print(float(10)) # 정수 -> 실수 변환. 10 -> 10.0

# 변수의 size (byte)
import sys
x = 2
print(sys.getsizeof(x))

print(bool(0)) # 0 --> False
print(bool(1)) # 0이외의 값 -> True

print(int(False))   # False --> 0
print(int(True))    # True --> 1

# 🟦 변수명규칙 (식별자 identifier 명명 규칙)
# 알파벳, 숫자, _  등 사용 가능
# 숫자로는 시작할수 없다
# 변수명에 띄어쓰기 불가
# 특수문자 불가
# 파이썬의 예약어(reserved word)는 변수명으로 사용불가
#      and,  as,  assert,  break,  class,  continue,  def,  del,  elif,  else,  except,  is,
#      finally,  for, from,  global,  if,  import,  in,  lambda,  nonlocal,
#      not,  or,  pass,  raise,  return,  try,  while,  with, yield

# 사용 가능한 변수명
lab_time = 10.2
abc2025 = 10
my_little_boy = "John" # (파이썬) snake notation, underbar notation
myLittleBoy = "John" # camel notation : java, JS, C#
__value23__ = 3.14

# 불가능한 변수명
# 55num = 33
# %%$^#$ = 33
# $abc = 10
# my-little-boy = "jhon" # - 불가
# aaa bbb = 333
# if = 100 # 예약어 불가

# 🟦 del() : 변수 제거
name = '모카'
print(name, type(name))

del(name)
# print(name, type(name))

# 😊 여러 변수를 한줄에 선언하기
a = 10; b = 20; c = 30
print(a, b, c)

#그러나 파이썬에서는 여러 변수를 선언할때 아래와 같은 표현을 더 많이 사용한다
# 파이썬 스러운 (pythonic) 한 방법
a, b, c = 100, 200, 300
print(a, b, c)

# 😊 기존의 변수값 증감...
a = 10
print('a = ', a)
a = a + 1 # 기존의 a 값을 +1 증가
print('a = ', a)

a = a * 2
print('a = ', a)

a = a - 1
print('a = ', a)

a = a // 7
print('a = ', a)

# 복합대입연산자 사용
a, b, c = 100, 10, 7
a += 10 # a = a + 10
b /= 2 # b = b / 2
c %= 2 # c = c % 2


print(a, b, c)

# ++, == <- 파이썬 이딴거 없다.

# 😊 변수 값 서로 바꾸기 (swap)
a, b = 11, 33
print('a = ', a, 'b = ', b)

# 임시 변수 사용 방법
temp = a
a = b
b = temp
print('a = ', a , 'b = ', b)

# 파이썬 다운 방법 (pythonic)
a, b = b, a
print('a = ', a , 'b = ', b)

# ------------------------------------------------
# 복소수 (complex)

a = 10 + 2j
print(type(a), a)

b = 1j

print(b * b)