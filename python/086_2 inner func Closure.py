# 🟦 Inner function (nested function)
# 함수안에서 함수 만들기

# 파이썬은 함수 '안'에서 함수가 정의되는 것을 허용
# 이를 inner function 혹은 nested function 이라 한다

# def 함수이름1():
#     코드
#     def 함수이름2():
#         코드


def print_hello():
    hello = 'Hello World!'

    # inner function 정의
    def print_message():
        print(hello) # 바깥쪽 scope 의 변수는 사용 가능. (읽기 동작)

    print_message()

print_hello()

print('-' * 20)
# 함수를 리턴하는 함수

def multiplexer(x):

    def something(n): # inner func
        return x * n
    
    return something # inner func 자체를 리턴!

triple = multiplexer(3) # -> 리턴 def somethinh(n): return 3 * 2
double = multiplexer(2) # -> 리턴 def somethinh(n): return 2 * 2

print(triple(100), triple(10), triple(1000))
print(double(100), double(10), double(1000))

# 위 코드를 lambda function 으로 변경

multiplexer = lambda x: lambda n: x * n

triple = multiplexer(3) # -> 리턴 lambda n: 3 * n
double = multiplexer(2) # -> 리턴 lambda n: 2 * n

print(triple(100), triple(10), triple(1000))
print(double(100), double(10), double(1000))

print('\n🟦inner function 에서 scope 의 문제')
# 기본적으로 inner function 은 outer function 의 local 변수 사용 가능.

#안쪽 함수 print_message에서는 바깥쪽 함수 print_hello의 지역 변수 hello를 사용할 수 있습니다.
# 즉, 바깥쪽 함수의 지역 변수는 그 안에 속한 모든 함수에서 접근할 수 있습니다

def greetings(x):
    def say_hi():
        print(x)  # 바깥쪽 함수의 지역변수 x 읽기

    say_hi()


greetings('안녕하세요?')

# 위에서 say_hi  안의 의 x 는 외부 scope 의 x 다


# --------------------------------------------------
def foo():
    x = 10 # x 는 foo 의 지역변수 (쓰기 동작)

    def goo():
        x = 20 # x 는 goo 의 지역변수 (쓰기 동작)

    goo()
    print('foo의 x=', x)

foo()

print('-' * 20)

def count(x):
    def increment():
        x = x + 1 # UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
        print(x)

    increment()
    
# count(5)

print('\n😂nonlocal 키워드')
def count(x):
    def increment():
        nonlocal x # 바깥쪽 함수의 지역변수 x 를 사용
        x = x + 1 # UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
        print('inner x=', x)

    increment()
    print('outer x=', x)

count(5)

# nonlocal 은 가까운 함수부터 지역 변수를 찾고, 지역 변수가 없으면 계속 바깥쪽으로 나가서 찾습니다
# 실무에서는 이렇게 여러 단계로 함수를 만들 일은 거의 없습니다. 
# 그리고 함수마다 이름이 같은 변수를 사용하기 보다는 변수 이름을 다르게 짓는 것이 좋습니다.



print('\n🟦 Closure 클로저')

def calc():
    a = 3 # a, b 는 calc() 의 지역변수
    b = 5

    def mul_add(x):
        return a * x + b # 함수 바깥쪽에 있는 지역변수 a, b 를 사용하여 계산
    
    return mul_add  # 내부에서 함수 mul_add 리턴


c = calc() # 함수 리턴, calc() 리턴과 함께 지역변수 a, b 는 소멸되었을터...
print(c(1), c(2), c(3), c(4), c(5)) # 그런데 a, b가 살아서 동작하고 있다?

# closure 란?
# 잘 보면 함수 calc가 끝났는데도 c는 calc의 지역 변수 a, b를 사용해서 계산을 하고 있습니다.
# 이와같이 함수를 둘러싼 환경(지역 변수, 코드 등)을 계속 유지하다가,  함수를 호출할 때 다시 꺼내서 사용하는 함수를 클로저(closure)라고 합니다.
#  여기서는 c에 저장된 함수가 클로저입니다.
# ‘자신을 둘러싼 스코프(네임스페이스)의 상태값을 기억하는 함수’

# 어떤 함수가 클로저 이기 위한 조건
# 해당 함수는 어떤 함수 내의 중첩된 함수(nested function)여야 한다.
# 해당 함수는 자신을 둘러싼(enclose) 함수 내의 상태값을 반드시 참조해야 한다.
# 해당 함수를 둘러싼 함수는 이 함수를 반환해야 한다.

# -------------------------
# lambda 로 클로저 만들기

def calc():
    a = 3
    b = 5

    return lambda x: a * x + b

c = calc()
print(c(11), c(22), c(33), c(44), c(55))

# Closure 를 사용하는 이유!

# ↑ closure 가 무슨 내부 '상태값' 을 갖는 것처럼 동작하게 만들수 있다
#  1.전역변수에 의존하지 않기 때문에 변수값의 변경에 대한 책임권한도 명확해 지고
#  2. 전역변수 사용시 발생할수 있는 충돌 문제로부터 자유롭다
#  3. 사용환경(context)에 맞게 임의대로 내부구조를 조정할 수 있다

# 연습 : 호출 횟수를 세는 함수 만들기
def counter():
    i = 0
    def count():
        nonlocal i
        i = i + 1
        return i

    return count

c = counter()
for i in range(10):
    print(c(), end=' ')
    
# [결과]    
# 1 2 3 4 5 6 7 8 9 10 
