# Assignment VS. Shallow Copy VS. DeepCopy
# 대입연산 vs. 얕은복사 vs. 깊은복사
# 파이썬 프로그래밍에선 위 동작들을 꼭 이해해야 합니다.

a = 10
b = a
print(a, b)
print(id(a), id(b))

a += 1
print(a, b)
print(id(a), id(b))
# -------------------------------------------
A = [1, 2, 3]
B = A
print(A, B)
A[1] = 20
print(A, B) # A 를 변경했는데? B값도 변경된다!?


# -----------------------------------------------
# id()
# literal <- 코드상에 직접 작성하는 객체(값)
# 중복된 literal, 중복된 immutable 객체는 새로 생성하지 않는다.
num1 = 10
num2 = num1
print(num1 is num2) # is 연산자. 두 변수가 같은 주소를 참조하는지 여부

num1 = num1 + 2 # 새로운 int 객체 생성.
print(num1 is num2)
# ------------------------------------
num1 = 10
num2 = num1
print(id(num1), id(num2))
num3 = 5
print(id(num3)) # num1, num2 와는 다른 id (주소)
num3 *= 2
print(id(num3))

# --------------------------
# 문자열(str) 의 경우
name1 = 'John'
print(name1, id(name1))

name2 = 'Jo' + "hn"
print(name2, id(name2)) # 이전 name1 과 같은 주소

# ----------------------------------------------------------
print('\n😊 얕은복사 (shallow copy)')
# 새로운 인스턴스(객체)를 만들고 인스턴스(객체)의 '값' 만 복사

# list 의 얕은복사 방법들

# 방법1  copy() 메소드 사용
# 방법2  범위지정 [:]  사용
# 방법3  list() 함수 사용
# 방법4  copy.copy() 사용

# 방법1  copy() 메소드 사용
x = [10, 20, 30]
y1 = x # 대입 연산자
y2 = x.copy() # 얕은 복사

print(f"""
x: {x}
y1: {y1}
y2: {y2}
""")

# == : list 안의 원소들이 같은지 비교
print(x == y1, x == y2, y1 == y2)

print(id(x), id(y1), id(y2))

# is : 동일 객체인지 비교 (주소 비교)
print(x is y1, x is y2, y1 is y2)

x[1] = 200
print(f"""
x: {x}
y1: {y1}
y2: {y2}
""")

# 방법2  범위지정 [:]  사용
x = [10, 20, 30]
y1 = x # 대입 연산
y2 = x[:] # 얕은 복사

# 방법3  list() 함수 사용
x = [10, 20, 30]
y1 = x # 대입 연산
y2 = list(x) # 얕은 복사

# 방법4  copy.copy() 사용
import copy

x = [10, 20, 30]
y1 = x # 대입 연산
y2 = copy.copy(x) # 얕은 복사

print('\n😊 얕은복사의 한계')
x = [1, 2, ['A', 'B', 'C']]
y = x.copy () # 얕은복사
print(f'x:{x}\ny:{y}\n')

print(x == y, x is y)

x[0] = 'ptyhon'
print(f'x:{x}\ny:{y}\n')

y[-1][-1] = 'F' # y 값을 바꿧는데? x 값도 바뀌어 있다?
print(f'x:{x}\ny:{y}\n')

print('\n😊 깊은복사 (deepcopy)')
x = [1, 2, ['A', 'B', 'C']]
y = copy.deepcopy(x)
print(f'x:{x}\ny:{y}\n')

x[0] = 'python'
y[-1][-1] = 'F'
print(f'x:{x}\ny:{y}\n')




print('\n' * 5, '🟦 프로그램 종료')