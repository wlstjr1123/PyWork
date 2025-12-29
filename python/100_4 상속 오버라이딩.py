# 클래스의 상속(inheritance)

# 기존의 만들어진 클래스를 상속받아 새로운 클래스 정의 가능

# 상속받아 만들어진 클래스는 기존의 클래스의 메소드, 객체변수 를 그대로 가지고 있다.
# 상속받은뒤, 새로운 객체변수, 메소드 추가 할수 있다.
# 상속받은뒤, 상속받은 메소드 재정의 가능 (오버라이딩)

# 상속의 장점:
#    기존의 코드를 다시 재작성 할 필요 없이. 새로이 변경 추가 되는 코드에만 집중할수 있기 때문에 생산성 향상

# 기존의 클래스 상속하여 새로운 클래스 정의하는 구문
#    class 새클래스명(기존의 클래스명)
#    class 새클래스명(기존클래스1, 기존클래스2, ...)  <-- 다중상속 허용

# 기존의 클래스를 '부모클래스(parent class)' 라고 하고  (혹은 super class,  base class ...)
# 상속받은 클래스를 '자식클래스(child class) 라고 한다  (혹은 sub class, derived class ...)

print("\n😊 왜 상속이 필요한가?")


class BasicTV:

    def __init__(self):
        self.power = False  # 전원
        self.channel = 1  # 채널
        self.volume = 1  # 볼륨

    def display_info(self):
        print("전원:", self.power)
        print("채널:", self.channel)
        print("볼륨:", self.volume)

tv1 = BasicTV()
tv1.power = True
tv1.channel = 24
tv1.volume = 14

tv1.display_info()

class SmartTV:

    def __init__(self):
        self.power = False      # 전원
        self.channel = 0        # 채널
        self.volume = 0         # 볼륨
        self.IP = "192.168.0.1" # IP

    def display_info(self):
        print("전원:", self.power)
        print("채널:", self.channel)
        print("볼륨:", self.volume)
        print("IP:", self.IP)

print()
tv2 = SmartTV()
tv2.power = True
tv2.channel = 10
tv2.volume = 5
tv2.IP = "192.168.0.2"

tv2.display_info()

# 상속을 사용한 SmartTV 정의


# BasicTV
#   └─ SmartTV

class SmartTV(BasicTV):

    def __init__(self): # 생성자 재정의
        super().__init__()
        self.IP = "192.168.0.1" # 새로 추가되는 속성

    def display_info(self): # 메소드 재정의
        super().display_info()
        print("IP:", self.IP)



tv3 = SmartTV()
print()
tv3.display_info()
print(tv3.__dict__)

from pprint import pprint
pprint(SmartTV.__dict__)

pprint(BasicTV.__dict__)

class SmartTV(BasicTV):

    def __init__(self): # 생성자 재정의
        # super().__init__()
        BasicTV.__init__(self)
        self.IP = "192.168.0.1" # 새로 추가되는 속성

    # 클래스가 상속관계에 있을때,
    # 클래스의 메소드와 동일한 이름으로 자식 클래스 쪽에서 재작성 하는 것을
    # 메소드 오버라이딩 이라 한다
    def display_info(self): # 메소드 재정의
        # super().display_info()
        BasicTV.display_info(self)
        print("IP:", self.IP)



tv3 = SmartTV()
print()
tv3.display_info()
print(tv3.__dict__)

from pprint import pprint
pprint(SmartTV.__dict__)

pprint(BasicTV.__dict__)

print('-' * 20)
print('\n😊 Circle - Sphere 예제')
# 2차원 원 Circle
#  └─ 3차원 구 (球,Sphere)

#  1. '원' 객체 정의
#  클래스 이름 : Circle
#  생성자 : '반지름(radius)'를 받아서 초기화

#  get_area() : 면적을 계산하여 리턴하는 메소드
#  get_perimeter() : 둘레을 계산하여 리턴하는 메소드

# 2. '구' 객체 정의 <-- Circle 상속받아 정의
#  클래스 이름 : Sphere

#  get_area() : 구 의 면적
#  get_volume() : 구 의 부피 계산

import math

class Circle:
    def __init__(self, radius=0):
        self.radius = radius

    def get_perimeter(self):
        return 2 * math.pi * self.radius

    def get_area(self):
        return math.pi * self.radius ** 2

c1 = Circle(10)
print(c1.get_area(), c1.get_perimeter())

# Circle 을 상속받아서 Sphere(구) 객체를 만들어 보자

# 4/3 * PI * r**3  구의 부피
#  4 * PI * r**2   구의 면적

class Sphere(Circle):

    def get_area(self):
        return 4 * math.pi * (self.radius ** 2)

    def get_volume(self):
        return 4/3 * math.pi * (self.radius ** 3)

s1 = Sphere(10)
print(s1.get_area(), s1.get_perimeter(), s1.get_volume())

print('\n😊 상속과 생성자')
# 파이썬은 Java, C++, C#과는 달리 부모 생성자를 자동으로 호출하진 않는다.

class Vehicle:
    def __init__(self, speed):
        print("Vehicle 생성 speed=", speed)
        self.speed = speed

# vehicle1 = Vehicle(100)

class Car(Vehicle):
    ...

# car1 = Car() # -> Vehicle.__init__ 호출

# -------------------------------------------------------------
# 부모쪽에 default 매개변수 지정
class Vehicle:
    def __init__(self, speed = 0):
        print("Vehicle 생성 speed=", speed)
        self.speed = speed

class Car(Vehicle):
    ...

car1 = Car()
car1 = Car(10)

# -------------------------------------------------------------
#
class Vehicle:
    test = 0
    def __init__(self, speed = 0):
        print("Vehicle 생성 speed=", speed)
        self.speed = speed

class Car(Vehicle):
    def __init__(self, oil=0):
        # 부모쪽의 생성자는 호출되지 않았다.
        print('Car 생성 oil=', oil)
        self.oil = oil

print()
car1 = Car()
car1 = Car(10)

# -------------------------------------------------------------
# 상속받은 자식쪽에서 생성자를 제공하는 경우 (오버라이딩)
# 부모쪽의 생성자를 명시적으로 호출해줄 필요가 있다.
class Vehicle:
    test = 0
    def __init__(self, speed = 0):
        print("Vehicle 생성 speed=", speed)
        self.speed = speed

class Car(Vehicle):
    def __init__(self, oil=0):
        super().__init__(20) # 명시적으로 부모의 생성자 호출
        print('Car 생성 oil=', oil)
        self.oil = oil

print()
car1 = Car()
car1 = Car(10)
print(car1.speed) # 에러 안남! 상송 받아옴.

# -------------------------------------------------------------
class Vehicle:
    test = 0
    def __init__(self, speed = 0):
        print("Vehicle 생성 speed=", speed)
        self.speed = speed

class Car(Vehicle):
    def __init__(self, speed=0, oil=0):
        # super().__init__(speed) # 명시적으로 부모의 생성자 호출
        Vehicle.__init__(self, speed)
        print(f'Car 생성 speed={speed} oil={oil}')
        self.oil = oil

print()
car1 = Car(speed=5, oil=9)

# -------------------------------------------------------
class HybridCar(Car):
    def __init__(self, electricity=0, speed=0, oil=0):
        super().__init__(speed, oil)
        print(f'HybridCar 생성 electricity:{electricity},speed:{speed},oil:{oil}')
        self.electricity = electricity

print()
hybrid1 = HybridCar(electricity=1000, speed=46, oil=700)
print(hybrid1.__dict__)


# ------------------------------------------
print('\n😊 클래스 밖에서 특정 객체의 부모 메소드 호출')

s1 = Sphere(10)
print('s1 의 면적:', s1.get_area())
print('s1 의 부모 get_area():', Circle.get_area(s1))
print('s1 의 부모 get_area():', super(Sphere, s1).get_area())
# super()는 보통 클래스 내부에서 메서드를 오버라이딩할 때 사용되지만,
# 클래스 외부에서도 사용이 가능합니다. 단, 외부에서 사용할 경우에는 super(클래스, 인스턴스) 형태로 명시적 호출이 필요함.
# super(클래스, 인스턴스).메서드이름(인자들)

# -------------------------------------------------------------------
# 언제 '상속' 관계로 만들것인가?

# IS-A 관계 -> 상속관계로 만든다
# HAS-A 관계 -> 클래스의 속성으로 만든다.

# Vehicle
#   └─ Car
#       └─ HybridCar

# Vehicle IS-A Car?  X
# Car IS-A Vehicle ?  O

# 반면에
# Car, Tire

# Car IS-A Tire ?   X
# Tire IS-A Car ?   X
#  따라서 위 둘은 상속관계로 만들면 안된다.

# Car HAS-A Tire ?  O
# Tire HAS-A Car ?  X

#  따라서 위 경우는 객체의 변수(필드)로 만들어 준

class Tire:
    ...

class Car:
    def __init__(self):
        self.tire1 = Tire()
        self.tire2 = Tire()
        self.tire3 = Tire()
        self.tire4 = Tire()

print('\n😊 isinstance() vs. is vs. ==')
# 객체간의 비교시
#    ■ == 는 '값(value)의 동등성(equality)' 비교.  
#        기본적으로 __eq__ 메서드가 정의한 "값" 비교 수행결과,
#        __eq__ 가 정의되어 있지 않은 경우 is 결과값으로 동작

#    ■ is 는 '동일객체' 여부 (동일성 identity)
#         id() 값 (메모리 주소) 가 동일한지 비교

#    ■ isinstance()  는 객체가 특정 클래스(또는 그 하위 클래스)의 인스턴스인지 확인 (타입체크 용)
#         isinstance(obj, classinfo)
#             obj: 검사할 객체
#             classinfo: 클래스 또는 클래스들의 튜플

class Vehicle:
    def __init__(self, speed = 100):
        self.speed = speed
class Car(Vehicle): pass
class HybridCar(Car): pass

v = Vehicle()
c = Car()
h = HybridCar()

print(isinstance(v, Vehicle)) # True
print(isinstance(v, Car)) # False

print(isinstance(c, Car)) # True
print(isinstance(c,Vehicle)) # True
print(isinstance(c,HybridCar)) # False

print(isinstance(h, Car)) # True
print(isinstance(h,Vehicle)) # True
print(isinstance(h,HybridCar)) # True

print(isinstance(v, (list, dict, HybridCar))) # False
print(isinstance(v, (list, dict, Vehicle))) # True (주어진 타입중 하나라도 참이면 True)

# ------------------------------
print()

v1 = [1, 2, 3]
v2 = v1 # 대입연산 주소값 복사
v3 = [1, 2, 3] # 새로운 객체 생성

print(v1 is v2, id(v1), id(v2)) # True (동일 객체)
print(v1 is v3, id(v1), id(v3)) # False (다른 객체)

print(v1 == v3) # 값을 비교 True
print(v1.__eq__(v3)) # list 는 __eq__ 가 정의되어 있다

# --------------------------------
print()
class Vehicle:
    def __init__(self, speed = 100):
        self.speed = speed

v1 = Vehicle(200)
v2 = v1
v3 = Vehicle(200)

print(v1 is v3) # 다른 객체니까!
print(v1 == v3) # __eq__ 가 없다면 -> __eq__ 의 결고는 is 의 결과닷

# --------------------------------
print()
class Vehicle:
    def __init__(self, speed = 100):
        self.speed = speed

    def __eq__(self, other): # == 연산자 정의
        return self.speed == other.speed

v1 = Vehicle(200)
v2 = v1
v3 = Vehicle(200)

print(v1 is v3)
print(v1 == v3)