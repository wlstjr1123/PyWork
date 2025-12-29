from matplotlib.patches import Rectangle


# 지금까지의 프로그래밍은 '명령 중심'

# ex) 아래와 같이 goto() 함수 안에 필요한 인자를 넘겨준다

# goto("이길자", "집(논현동 188)")
# goto("김해성", "집(서초동 333)")
# 함수 중심이라는 것은 곧 '동작' 중심이라는 거다.
# 그러나 이는 '실세계'를 표현하는데는 한계각 있다.


# 사람이 인지하는 세상은 '객체 중심' 이기 때문이다

# '객체 중심' 프로그래밍은 다음과 같다.

# 예시]
# Person 클래스(class) 안에 다음의 '틀' 을 정의
#     - 이름 : 이름 정보 담는 '속성'
#     - 집주소 : 주소 정보 담는 '속성'
#     - goHome() : 집으로 가는 '동작' 수행

# 사람객체(object)들 생성
# lee = Person("이길자", "논현동 188") <- 이름, 집주소 등에 대한 정보가 객체에 담김
# kim = Person("김해성", "서초동 333") <- 이름, 집수소 등에 대한 정보가 객체에 담김

# lee.goHome()
# kim.goHome()

# 프로그래밍의 중심이 '함수' 중심이 아니라, 각각의 객체 중심( lee, kim )..


# 객체는 클래스로 정의를 하고
# 클래스를 통하여 객체를 생성한다   생성된 객체를 인스턴스(instance) 라 한다

# 흔히 클래스(Class ) 를 '붕어빵 틀'이라 하고
# 객체(object) 를 Class 로 찍어낸 '붕어빵'에 비유하곤 한다


# 파이썬에선 다음 순서대로 클래스를 사용한 객체중심 프로그래밍을 한다
#     ① 클래스 정의, class 키워드 사용
#     ② 객체 생성 (생성자 사용),생성된 객체를 '인스턴스(instance)' 라 한다
#     ③ 객체 사용 (객체의 변수, 메소드)

# 클래스 이름은
# 변수나 함수 이름 정의하는 규칙과 거의 동일하나
# 관례적으로 첫글자는 대문자로 한다


# 클래스 정의 (붕어빵 틀) . 새로운 type 정의
class Cookie:   # 클래스 이름은 관례적으로 대문자로 시작.
    ...

# 객체 생성 (붕어빵 찍어내기)
a = Cookie() # Cookie 객체 생성
b = Cookie() # 인스턴스는 여러개 생성 가능
c = Cookie()


print(type(a), type(b), type(c))
print(type(a) is Cookie)
print(a == b)   # False, 타입만 같을 뿐 다른 인스턴스다.
                # == 비교연산자는 __eq__() 의 결과. <- 이를 재정의 하면 객체간 비교연산 가능

print([10, 20, 30] == [10, 20, 30])





# 클래스를 통해 만들어진 객체를 인스턴스(instance)라고도 한다
# 객체와 인스턴스는 다소 혼용되어 표현되기도 한다.
# "a 는 Cookie 의 객체" 다
# "a 는 Cookie 의 인스턴스" 다

#----------------------------------------------------------------

# 객체의 '속성' --> 객체변수로 정의
# 객체의 '동작' --> 객체함수(메소드)로 정의

# 클래스 가 가져야 하는 변수를 '객체변수(instance variable)',
# 혹은 속성값 (attribute value) 혹은 멤버변수(member variable) 혹은 필드(field) 라고도 함.
# 어떠한 메소드에서도 self. 키워드를 사용하여 정의 가능하고
# 인스턴스를 통해 생성도 가능.

# 객체변수 사용구문   . 사용
#   객체.객체변수

# 생성자 (Constructor)  __init__()
# 객체가 생성될때 '자동'으로 호출되는 특별한 메소드
# 주로 객체변수를 정의하고 초기화 하는 역할 수행

# 클래스 안에서 정의된 함수를 메소드(method) 라 함
# 메소드 호출 구문    . 사용
#    객체.메소드()
# 메소드가 호출될때는 해당 '객체' 에 대해서 동작하게 됨

# 모든 메소드는 기본적으로 첫번째 매개변수가 self 이다.


print('\n😊 🟦 객체변수, 생성자')
# 사각형 이란 객체에 대해 설계해보자.
# 사각형 클래스를 정의해보자.

# 사각형의 속성은? -->  가로(width),  세로(height)
# 사각형의 동작은? --> ??

# Rectangle 객체 정의 (클래스 정의,  붕어빵틀 제작)

class Rectangle:

    def __init__(self):
        print('Rectangle() 생성자 호출')
        # 객체변수(속성)들 선언, 초기화
        self.width = 0
        self.height = 0

r1 = Rectangle() # 객체 생성될 떄 생성자 (__init__)은 자동 호출된다.
r2 = Rectangle()

print('r1.width =', r1.width)
print('r1.height =', r1.height)

print('r2.width =', r2.width)
print('r2.height =', r2.height)

r1.width, r1.width = 100, 200
r2.height, r2.height = 50, 30

print(r1.width, r1.height)
print(r2.width, r2.height)

# width, height 는 각 인스턴스별로 '각각' 가지고 있다.

# print(r1.area)
r1.area = 19 # r1 인스턴스에 새로운 area 라는 attribute 추가됨.
print(r1.area)
# print(r2.area) # 여긴 없다



print('\n😊 🟦 메소드')
# 사각형의 동작? ----> 객체 메소드(함수)로 정의
#   - 사각형의 넓이를 구하기
#   - 사각형의 둘레를 구하기

class Rectangle:

    def __init__(self):
        print('Rectangle() 생성자 호출')
        # 객체변수(속성)들 선언, 초기화
        self.width = 0
        self.height = 0

    # 사각혀의 넓이 구하기
    def get_area(self):
        area = self.width * self.height
        return area

    # 사각형의 둘래 구하기
    def get_perimeter(self):
        return (self.width + self.height) * 2

    def set_size(self, w, h):
        self.width = w
        self.height = h

r1 = Rectangle()
r2 = Rectangle()

r1.height, r1.width = 10, 20
print(r1.get_area(), r1.get_perimeter())
print(r2.get_area(), r2.get_perimeter())


print('\n😊 첫번째 매개변수self')
print(r1.get_area()) # 이는 Rectangle.get_area(r1) 와 같이 동작
print(Rectangle.get_area(r1)) # r1 이 self 로 전달되는 거다!

r2.set_size(5, 100)
Rectangle.set_size(r2, 5, 100)
print(r2.get_area(), r2.get_perimeter())





# 🟦 첫번째 매개변수 self
# TODO


print('\n😊 🟦 생성자 매개변수')
class Rectangle:

    def __init__(self, width=1, height=2): # 생성자 매개변수, 디폴트 매개변수 사용 가능
        print(f'Rectangle({width}, {height}) 생성자 호출')
        # 객체변수(속성)들 선언, 초기화
        self.width = width
        self.height = height

    # 사각혀의 넓이 구하기
    def get_area(self):
        area = self.width * self.height
        return area

    # 사각형의 둘래 구하기
    def get_perimeter(self):
        return (self.width + self.height) * 2

    def set_size(self, w, h):
        self.width = w
        self.height = h

r1 = Rectangle()
print(r1.get_area())

r1 = Rectangle(30, 20)
# Rectangle.__init__(r1, 5, 10)
print(r1.get_area())

my_str = "냥냥냐옹이"
print(my_str.replace('냥', '멍'))
print(str.replace(my_str, '냥', '멍'))


r2 = Rectangle(100)
print(r2.width, r2.height)

r3 = Rectangle(width=33, height=44)
print(r3.width, r3.height)

r4 = Rectangle(**{'width': 333, 'height': 444})
print(r4.width, r4.height)


# 🟦 오버로딩
# 오버로딩(overloading) ??
#   동일 이름의 메소드를 중복해서 여러개 정의하는 것.
#   매개변수 리스트 등을 달리하여 중복 정의 가능.
#   객체지향 기술에서 메소드의 다형성중 하나

#  파이썬에선 함수의 오버로딩이 존재하진 않지만
#  디폴트 파라미터,  가변매개변수 (*args, **kwargs) 등을 사용하면 동일한 효과를 볼수 있으니 잘 활용해보자


print('\n😊 🟦 인스턴스 고유 id')
#   객체 주소
print(id(r1), id(r2), id(r3), id(r4))

print('\n😊 🟦 __dict__ 속성')
# namespace 정보

# 인스턴스의 __dict__ 속성
print(r1.__dict__)
print(r2.__dict__)
print(r3.__dict__)

print()
r1.area = 1234
print(r1.__dict__)
print(r2.__dict__)
print(r3.__dict__)

# 클래스의 __dict__속성
from pprint import pprint
pprint(Rectangle.__dict__)

Rectangle.nick = 'Moka'

pprint(Rectangle.__dict__)

print(Rectangle.nick)
print(r1.nick)

# 🟦 클래스 멤버 (속성, 메소드) 추가 삭제 가능!
del(r3.height)

print(r1.__dict__)
print(r2.__dict__)
print(r3.__dict__)

print('\n😊 Circle 객체 생성 연습')
# 클래스이름: Circle
#   속성: 반지름

#   생성자: 매개변수(반지름)

#   메소드:
#       원의 둘레계산
#       원의 넓이계산

import math

class Circle:
    def __init__(self, radius=0):
        self.radius = radius

    def get_perimeter(self):
        return 2 * math.pi * self.radius

    def get_area(self):
        return math.pi * self.radius ** 2

c1 = Circle(10)
print(c1.get_perimeter())
print(c1.get_area())

print('\n 실습] 2차원 좌표객체 Point2D')
#  클래스 정의 Point2D

#  객체변수는 x, y

#  생성자 : x, y 초기화

#  메소드
#    좌표 리턴 get_point() -> (x, y)
#    원점에서 부터 거리 계산 get_distance() -> float
#    두 점 사이의 거리 계산 get_distance_from(other:Point2D) -> float
class Point2D:

    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

    def get_point(self):
        return (self.x, self.y)

    def get_distance(self):
        x1, y1 = self.get_point()
        return math.sqrt(x1 ** 2 + y1 ** 2)

    def get_distance_from(self, other):
        x1, y1 = self.get_point()
        x2, y2 = other.get_point()
        return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


p1 = Point2D(10, 20)
p2 = Point2D(30, 40)
print(p1.get_distance())
print(p1.get_distance_from(p2))




# print(r3.get_area())
