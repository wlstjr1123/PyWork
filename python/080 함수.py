# 함수(Function)

# 🟦 함수는 무엇이고, 왜 만드나
# 프로그래밍에서 동일한(혹은 거의 비슷한) 내용의 코드가 반복될때가 있다.
# 바로 이러한 코드 낭비를 없애기 위해
# 반복되는 코드를 묶어서 하나의 함수로 정의해 놓고 사용하는 것이다

# 즉, 반복되는 부분이 있을 경우 "반복적으로 사용되는 가치 있는 부분"을
# 한 뭉치로 묶어서
# "1. 어떤 입력값을 주었을 때,
#  2. 어떠한 일을 수행하고,
#  3. 어떤 결과값을 돌려준다" 라는식의
# 함수로 작성하는 것이 현명하다.

# 🟦 함수 정의와 호출
# 함수 만들기 (함수 정의 : Function Definition)

# def 키워드로 작성

# def 함수이름( 매개변수 들):
#     함수 본체 <수행할 문장1>
#     함수 본체 <수행할 문장2>
#     ...

# 함수의 동작 정의
#   입력(매개변수) -> 본체 수행 -> 결과(리턴)

# 함수이름은 변수 이름 작성과 거의 동일한 규칙

#----------------------------------------------------------
# 함수 호출 (함수 사용 )  Function call, invoke
# 함수호출시 넘겨지는 인자(parameter) 값들은
# 함수의 매개변수(argument)들이 받습니다.
# 매개변수는 0개, 한개, 여러개 있을수 있을수 있습니다

# 함수에는 리턴값이 있다.
# 리턴값은 함수를 호출(call) 한쪽에 돌려준다
# return 키워드로 리턴값을
# 함수 본체 수행중 return 을 만나면 함수를 종료 하게 됩니다
# 어떠한 타입도 리턴할수 있다.
# 리턴값은 없을수도 있다. None 리턴

print("안녕하세요")
print("제 이름은 최한빈 입니다")

print("안녕하세요")
print("제 이름은 이승원 입니다")

print("안녕하세요")
print("제 이름은 김기현 입니다")

print("안녕하세요")
print("제 이름은 김유진 입니다")

# 반복되는 코드들이 보인다...

# 함수 정의
def say_anthem():
    print("동해물과 백두산이")
    print("마르고 닳도록")
    print("하느님이 보우하사")
    print("우리나라 만세")

# 함수 호출
say_anthem()
say_anthem()

print()
print(type(say_anthem))


# 🟦 매개변수(parameter, argument)
def say_name(name): # 매개변수 1개
    print('안녕하세요')
    print('제 이름은', name, '입니다')

# 매개변수 지정된 함수는 호출시
# 반드시 매개변수에 넘겨줄 값 (인자값)이 있어야 한다

# say_name(인자값)
say_name('누렁이')
print()
say_name('두부')
print()
# say_name() # 에러

def say_age(age):
    print('제 나이는요...')
    print(age, '살 입니다.')

say_age(100)
say_age(23)
say_age(77)

def say_hello(name, age):
    print("안녕하세요")
    print("제 이름은", name, "입니다")
    print("제 나이는", age, "입니다")

say_hello('모카', 7) # 2개의 positional argument 전달
say_hello('야옹이', 19)

# say_hello(7, '모카')

# keyword argument
# name=value 쌍으로 전달하는 호출
say_hello(name = '먼지😊', age = 6)
say_hello(age = 6, name = '먼지😊')
# say_hello(age = 6, name = '먼지😊', 집사 = '강대광')

say_hello('라온', age=1)
# say_hello(age=1, '라온')
    # '호출' 시 keyword argument 뒤에 positional argument 붙을수 없다
    # positional argument : 호출시 값만 명시 
    # keyword argument : 호출시 이름=값 명시

# 함수 호출 관련 디버깅 명령
# step into : 실행할 함수 내부로 이동
# step out : 실행중인 함수 리턴까지 진행
# 호출스택 (call stack) : 함수 호출관계 모니터링

def say_hello2(name, age):
    print('😂' * 10)
    say_name(name)
    say_age(age)
    print('say_hello2() 종료')

say_hello2('로켓', 17)

# 🟦 return
# return [값]
#  -- 함수 종료
#  -- 호출한 쪽으로 '값 하나' 을 돌려준다 

def code_everyday():
    print("파이썬 열공중")
    print("Life is short")
    return
    print("You need Python")

code_everyday()

# 입력: 두개의 수를 입력 받아서 
# 수행: 덧셈을 수행한뒤
# 리턴: 덧셈 결과를 리턴
def add(a, b):
    result = a + b
    return result

print(add(10, 20))

out = add(11, 22)
print('out =', out)

print('out =', add(150, 40))

print('out =', add(10, add(10, 20)))

# 결론적으로 말하자면 함수의 리턴 값은 오직 '하나' 다
# 그런데 파이썬에선 여러개의 값도 리턴이 가능했다!  어떻게 가능?  tuple 로 리턴하면 가능하다.
# 기술적으로는 tuple 하나 만 리턴했지만, tuple 안에 값이 여러개 있기 때문에
# 여러개의 값을 리턴한것과 같은 효과를 보는것이다
def sum_and_mul(a, b):
    return a + b, a * b # 두개의 값이 담긴 tuple 하나를 리턴한거다.

result = sum_and_mul(3, 4)
print(result, type(result))
print(f'합 {result[0]} 곱 {result[1]}')

s, m = sum_and_mul(3, 4) # assignment unpacking
print(f'합 {s} 곱 {m}')

quotient, remainder = divmod(10, 3) # (몫, 나머지) 리턴
print(quotient, remainder)

# -----------------------------------

# 매개변수 검증. SCE 활용
print('\n😊 매개변수 검증. SCE 활용')
def get_name(animal):
    return animal['name']

dog = {'name': '모카'}
print(get_name(dog))

dog = None
# print(get_name(dog)) # 에러

# 검증코드 추가
def get_name(animal):
    return animal and animal['name']

dog = None
print(get_name(dog))

dog = {'age': 5}
# print(get_name(dog)) # KeyError: 'name'

# 검증코드 추가
def get_name(animal):
    name = animal and animal.get('name', '이름이 없는 동물')
    return name

dog = {'age': 5}
print(get_name(dog))


# 🟦 디폴트 매개변수 (Default Arguments)
# 함수정의시 매개변수에 디폴트 값을 지정해 주면,  호출시 생략가능하다
# 생략된 상태에서 호출되면 디폴트 값으로 작동된다

# 디폴트 매개변수 작성 구문
#    def 함수명(매개변수명=디폴트값)

print('\n😊 디폴트 매개변수')
def say_myself(name, old, gender='M'):
    print(f"제 이름은 {name} 입니다")
    print(f'나이는 {old} 입니다')
    
    # (gender == 'M') and print('남자입니다')
    # (gender == 'F') and print('여자입니다')
    print({'M': '남자입니다', 'F':'여자입니다.'}.get(gender))
    print()

say_myself('로켓', 1, 'M')
say_myself('누렁이', 10) # gender 값으 디폴트 값으로 동작.
say_myself('야옹이', 19, 'F')

# 기본동작, 많이 사용하는 동작등을 설정하는데 
# 디폴트 매개변수 사용 

print('hello', end='\n')  # end='\n' <-- 디폴트 매개변수
print(10, 20, 30, sep=' ') # sep=' ' <-- 디폴트 매개변수
print(10, 20, 30, sep=':')

# 디폴트 매개변수, 주의 사항
# 디폴트 매개변수 사용하여 함수 정의시
# default argument  다음에 non-default  argument 정의 불가!!
# def say_myself(name, adult = True, age):
#     print(f'이름은 {name} 입니다')
#     print(f'나이는 {age} 입니다')
#     print('성인' if adult else '미성년자')




# ────────────────────────────────────────────────────
# 🟦 Argument Packing
# 함수 정의할때의 *

# 가변매개변수 *args
# 입력값이 몇개가 올른지 모른다, 임의의 개수 positional argument 받기

# 가변매개변수(various arguments) 함수 구문

# def 함수이름(*매개변수):
#     <수행할 문장>
#     ...

# 함수 호출시 전달된 복수개의 매개변수는 하나의 tuple 의 형태로 묶여서(packing) 다루어진다
# 가변 매개변수도 어떠한 이름으로도 가능하긴 하나  관례적으로 args 를 많이 사용한다

print('\n😊 Argument packing')
def var_args(*args):
    print(type(args), args, f'{len(args)}개')

var_args(10)
var_args(10, 20, 30)
var_args()

print()
def sum_many(*args):
    return sum(args)

print(sum_many(10, 20, 30))
print(sum_many(0.1, 10.4, 213.3435, -455.33))

# 다른 비가변 매개변수와 가변매개변수 혼합 사용 가능
# 그러나, 가변매개변수는 뒤에 오는 것을 추천한다
def sum_or_mul(operation, *args):
    result = None
    
    if operation == 'sum':
        result = 0
        for i in args:
            result += i
    elif operation == 'mul':
        result = 1
        for i in args:
            result *= i

    return result

print(sum_or_mul('sum', 10, 20, 30))
print(sum_or_mul('sum', 10, 20, 30, 40, 50))
print(sum_or_mul('mul', 10, 20, 30, 40, 50))

# ↓ 함수 정의가 되기는 하나...
def sum_or_mul(*args, operation):
    result = None
    
    if operation == 'sum':
        result = 0
        for i in args:
            result += i
    elif operation == 'mul':
        result = 1
        for i in args:
            result *= i

    return result
# sum_or_mul(10, 20, 30, 'sum') # 에러 (10, 20, 30, 'sum') -> args로 packing 됨
print(sum_or_mul(10, 20, 30, operation='sum'))

# 여러개의 가변 매개변수 불가
# def my_func(a, b, *args, *args2):
#     ...

print('\n', '-' * 10)
# 키워드 매개변수 **kwargs
# kwargs : keyword argument 약자

# 함수호출시 함수의 인수로 key = value 형태로 주어지면
# 함수에선 kwargs 가 dict 형태로 packing 하여 받아옴

def my_func(**kwargs):
    print(type(kwargs), kwargs)

# my_func('john') # 에러
my_func(name = '먼지')
my_func(name = '먼지', 집사='강대광')
my_func()
my_func(a = 1, b = 2, c = 3, d = 4)

# *args, **kwargs 같이 사용 가능
def my_func(*args, **kwargs):
    print(args, kwargs)

my_func(1, 2, 3, 4, name = '두부', 집사 = '강민경')
my_func(1, 2, 3, 4)
# my_func(1, 2, 3, 4, name = '두부', 집사 = '강민경', 4, 5, 6)
# ↑ 함수 호출시 keyword argument  다음에 positional argument  명시 불가    


# ────────────────────────────────────────────────────
# 🟦 Argument Unpacking
# 함수 호출할때의 *

print('\n😊 Argument Unpacking')
def print_val(kor, eng, math):
    print(kor, eng, math)
    print('총점=', kor + eng + math)

print_val(10, 20, 30)

score = [11, 22, 33]
# print_val(score) # 에러 score -> kor 에만 전달
print_val(score[0], score[1], score[2])
print_val(*score) # --> print_val(11, 22, 33)
print(*(100, 200, 300)) # --> print_val(100, 200, 300)
print_val(*"홀앙희") # ---> print_val('홀', '앙', '희')

print('\n', '-' * 10)

def print_dict(name, email):
    print(f'name={name}, email={email}')

print_dict('모카', 'mocca@mail.com')
print_dict(name='로켓', email='rocket@mail.com')

animal = {'name': '라온', 'email': 'raon@mail.com'}
# print_dict(animal) # 에러
print_dict(name=animal['name'], email=animal['email'])

print_dict(**animal) # -> print_dict(name=animal['name'], email=animal['email'])
print_dict(*animal) # -> print_dict('name', 'email')

# print(**{'aaa':100, 'email':'xxx@mail.com'}) # 에러

print('\n', '-' * 10)
# 키워드 전용 인자 (Keyword-only argument)
# 함수정의시 매개변수 첫번째에 * 를 명시하면
# 반드시 명시적으로 매개변수명을 사용하여 호출하든지 (keyword argument)
# dict 를 unpacking하여 호출해야 한다

def print_dict(*, name, email):
    print(name, email)

# print_dict('두부', 'tofu@mail.com') # 에러
print_dict(name='두부', email='tofu@mail.com')

my_dict = {'name': '두부', 'email': 'tofu@mail.net'}
print_dict(**my_dict)

# ------------------------------
# [퀴즈]
# log(10, 20, 30) 호출하면
# print(10, 20, 30) 으로 동작하게 하려면?

def log(*args, **kwargs):
    print(*args, **kwargs)

def log2(*args):
    ...

log2(10, end = 100)

log(10, 20, 30)
log(end = 'aaa', sep = '-2')

print('\n' * 5, '🟨 프로그램 종료')