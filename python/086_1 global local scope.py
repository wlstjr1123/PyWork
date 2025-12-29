# global variable, global scope
# 함수 바깥에서 선언한 변수.
#
# 스크립트 전체에서 접근할 수 있는 변수를 전역 변수(global variable)라고 부릅니다.
#
# 특히 전역 변수에 접근할 수 있는 범위를 전역 범위(global scope)라고 합니다

x = 10 # 전역변수

def foo():
    print(x) # 함수 안에서 전역변수 '사용' 가능 : ★ 읽기 동작

foo()

# 지역변수 local variable, local scop
# 지역 변수는 변수를 만든 함수 안에서만 접근할 수 있고, 
# 함수 바깥에서는 접근할 수 없습니다. 지역 변수가 접근할 수 있는 범위를 지역 범위(local scope)라 한다

def foo():
    y = 10 # foo() 의 지역변수
    print(y)

foo() # 함수 종료와 함께 지역변수는 소멸
# print(y) # 함수 바깥에서 함수의 지역변수 사용 불가.

# --------------------------------------------------------------
print('-' * 20)
# 함수 안에서 전역변수를 수정하려 하면 (★쓰기동작) 하면?

z = 550 # 전역 변수

def foo():
    z = 20 # z 는 foo() 의 지역변수
    print('foo() z=', z)

foo()
print('전역 z=', z)

# --------------------------------------------------------------
print('-' * 20)

a = 1 # 전역변수

def vartest(a): # 매개변수 a 는 함수 안에서만 사용하는 지역변수 a
    a = a + 1
    print('varest a=', a)

vartest(a) # 전역변수 a로 호출
print('전역 a=', a) # 1

# --------------------------------------------------------------
print('-' * 20)

a = 1

def vartest():
    a = a + 1   # 에러!  UnboundLocalError: local variable 'a' referenced before assignment
                # a 에 '쓰기' 동작을 하려 하기 때문에 지역변수로 인식하는데.  a + 1 연산 수행시 에러.
    print('varest a=', a)

# vartest()
print('전역 a=', a)

# 🟦 함수를 통해 전역변수 값을 '변경'하고 싶다면!
# 방법1 : return 값 활용 (추천)
# 방법2 : global 키워드 사용 (비추)

# -------------------------------------------------
# 방법1: return 활용
print('-' * 20 + 'return 활용')
a = 1

def vartest(a):
    a = a + 1
    return a # 변경된 지역변수 a 값을 리턴

a = vartest(a) # 전역변수 a 값을 변경
print('전역 a=', a)

# -------------------------------------------------
# 방법2: global 키워드 사용
print('-' * 20 + 'global 키워드 사용')

a = 1

def vartest():
    global a # 이 함수 안에선 전역변수 a를 사용하겠다고 선언
    a = a + 1
    print('varest a=', a)

vartest()
print('전역 a=', a)

# -------------------------------------------------
print('-' * 20)

# 없던 전역변수도 생성된다!?

def foo():
    global q # q 라는 전역변수가 없으면 새로이 전역변수 만듦
    q = 20
    print(f'foo() q=', q)

foo()
print('전역 q=', q)

print('\n네임스페이스 (name space)')
# '이름' 들이 사용되느 영역

import pprint
x = 10
pprint.pprint(locals()) # 전역 네임스페이스

print()
def foo():
    c, b, d = 10, 20, 40
    pprint.pprint(locals())

foo()

