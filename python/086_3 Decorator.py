# Decorator (데코레이터)

# Decorator 란
# 대상 함수를 wrapping 하고, 이 wrapping 된 함수의 앞뒤에
# 추가적으로 꾸며질 구문 들을 정의해서 손쉽게 재사용 가능하게 해주는 것이다

# Python 으로 작성된 Opensource 의 코드들을 보다 보면, 아래와 같이 @ 로 시작하는 구문 들을 볼 수 있다. 

"""
@decorator_
def function():
    print "what is decorator?"
    
@tf.function
def func():
    ...
"""

def send_sms(func): # func <= crawling 매개변수로 받는 함수가 '대상함수'
    
    def inner_func():
        result = func() # '대상함수' 실행
        print('👌SMS 를 보냅니다.')
        return result # inner_func가 return 하는 값이 대상함수 호출의 리턴값이 된다.

    return inner_func # 반드시 inner_func 를 리턴해야 한다.

@send_sms # decorator
def crawling():
    print('크롤링을 합니다')
    return '크롤링 결과'

result = crawling()
# 1. 호출은 crawling()을 하지만, 실제로는 Decorator 인 send_sms(crawling) 이 호출된다!!.  
# 2. send_sms가 리턴한 내부함수가 실행된다.
# 3. 그 내부함수의 리턴값이 최종 리턴값이 된다.
print('결과:', result)

print('-' * 20)

@send_sms
def preprocess():
    print("전처리를 합니다.")
    return "전처리 결과"

result = preprocess()
print('결과:', result)

print('\n😊 매개변수와 리턴값을 처리하는 decorator')

def trace(func):
    def wrapper(x, y): # 호출할 대상함수의 인자를 받음.
        result = func(x, y) # add(x, y) 가 실행
        print('{0}(a={1}, b={2}) -> {3}'.format(func.__name__, x, y, result))
        return result

    return wrapper

@trace
def add(a, b):      # 매개변수는 두 개
    return a + b    # 매개변수 두 개를 더해서 반환
 
print(add(10, 20))  

@trace
def mul(x, y):
    return x * y

print(mul(4, 5))

print('\n😊 가변인수 함수 데코레이터')
# get_max 함수와 get_min 함수는 가변 인수 함수입니다. 
# 따라서 데코레이터도 가변 인수 함수로 만들어줍니다. 
# 이때 위치 인수와 키워드 인수를 모두 받을 수 있도록 *args와 **kwargs를 지정해줍니다.


def trace(func):

    def wrapper(*argss, **kwargs):
        result = func(*argss, **kwargs)
        print('{}(args={}) -> {}'.format(func.__name__, argss, result))
        return result
    
    return wrapper
    

@trace
def get_max(*args):
    return max(args)

print(get_max(10, 20, 30, 40))


@trace
def get_min(**kwargs):
    return min(kwargs.values())

print(get_min(x = 10, y = 20, z = 30))

print('\n😊 데코레이터에 매개변수 전달하려면')
# 파이썬에서 데코레이터에 매개변수를 전달하려면, 
# 데코레이터를 함수를 반환하는 함수 형태로 감싸야 합니다. 즉, 3단계 함수 구조가 필요

# 1.데코레이터 함수의 외부 래퍼: 매개변수를 받음
# 2.실제 데코레이터 함수: 원래 함수를 받음
# 3.래퍼 함수: 원래 함수를 감싼 뒤 실행

def my_decorator(a, b):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f'데코레이터 인자:', a, b)
            result = func(*args, ** kwargs)
            return result
        return wrapper

    return decorator

@my_decorator('hello', 'MOKA')
def greet(name):
    print(f'안녕하세요, {name}님')
    return '왈왈'

print('결과', greet('모카'))





print('\n' * 5, '🟨 프로그램 종료')