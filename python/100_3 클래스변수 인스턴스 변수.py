from pandas.io.sas.sas_constants import sas_date_formats

print('\n😊 클래스메소드, 인스턴스 메소드')
# class method, instance method

class Foo:
    # 클래스 메소드 (class method)
    # self 가 안붙은 메소드, '클래스 이름.' 으로 사용
    def func1():
        print('function1')

    # 인스턴스 메소드 (instance method)
    # self 가 붙은 메소드 ,  '인스턴스 생성' 하여 사용
    def func2(self):
        print('function2')

f1 = Foo()
# f1.func1()

Foo.func1() # 클래스메소드는 '클래스이름.' 으로 호출
f1.func2() # 인스턴스메소드는 인스턴스 생성하여 사용


print('\n😊 클래스변수, 인스턴스 변수')
# class variable, instance variable

# self.변수이름  : <-- 인스턴스 변수
#       인스턴스 변수는 '인스턴스 마다' 생성        --> 인스턴스 네임스페이스에 생성
# 클래스 내부에서 선언된변수 <-- 클래스 변수  (self 가 안 붙음)
#        사용하려면 클래스이름.변수이름  으로 사용해야 함
#        클래스 변수는 '클래스에 딱 하나' 생성  --> 클래스 네임스페이스에 생성

class Account:

    num_account = 0     # ★클래스 변수 : 클래스 내부에서 선연된 변수,  self가 안붙는다. 클래스 이름의 네임스페이스 소속
                        #        클래스변수는 가.급.적   '클래스이름.클래스변수이름'으로  사용하자.

    def __init__(self, name):
        print(f'Account({name}) 생성')
        self.name = name #  ★인스턴스 변수 : self 가 붙은 변수.  인스턴스 이름의 네임스페이스 소속
        Account.num_account += 1

    # 소멸자 (destructor) : 인스턴스가 소멸될때 자동으로 호출
    def __del__(self):
        print(f'Account({self.name}) 소멸')
        Account.num_account -= 1


print(Account.num_account) # 클래스 변수는 인스턴스 없이도 사용

acc1 = Account('회사')
print(Account.num_account)

acc2 = Account('누렁이')
# 클래스변수를 인스턴스이름. 으로 사용 가능하긴 하나. 비추!
print(Account.num_account, acc1.num_account, acc2.num_account)

from pprint import pprint
pprint(acc1.__dict__)
pprint(acc2.__dict__)
pprint(Account.__dict__)

del(acc2)

print(Account.num_account)

# ----------------------------------
# [주의사항❤️]

class Foo:
    num_instance = 0 # (1)

    def __init__(self):
        self.num_instance += 1 # (2)

        # self.num_instance = 0 # = self.num_instance + 1

obj = Foo() # Foo.__init__(obj)
print(Foo.num_instance) # (1) # Foo
print(obj.num_instance) # (2)

pprint(obj.__dict__)
pprint(Foo.__dict__)


print('\n🟦 PartTimer 설계')

# '매 직원(PartTimer)'에 공통적으로 적용되는 자료
# - 시급
# - 전체 직원수

# 각 직원별 객체 생성시 직원별로 '별칭'과 '근무지' '급여총액' 초기화 (속성)
#   '근무지' 생략시 '113동' 으로 지정
#   직원별로 '급여총액'  0으로 초기화

# 직원의 급여 계산하기(동작)
#    '몇시간 근무',  '+상여금'  에 따른 직원급여 계산
#   '상여금' 은 지정안하면 0 으로 처리


# 예시]
# park = PartTimer('라이언')   // park 은 ‘라이언’ 이라는 닉네임의 직원으로 등록

# park 이 4시간 일한 급여 총액은?  → 34400
# park 이 2시간 일한 급여 총액은? → 17200
# park 이 2시간 일한 급여 + 상여급 2000 총액은? → 19200

class PartTimer:
    # 클래스 변수
    hour_rate = 10320 # 시급
    total_part_timers = 0 # 전체 직원수

    def __init__(self, nickname, workplace='113동'):
        self.nickname = nickname    # 별명
        self.workplace = workplace  # 근무지
        self.total_wage = 0         # 급여 총액
        PartTimer.total_part_timers += 1

    # 급여계산
    def calc_wage(self, hours, bonus=0):
        self.total_wage = hours * PartTimer.hour_rate + bonus
        return self.total_wage

ryan = PartTimer('라이언s')
neo = PartTimer('네오', '127-1동')

print(ryan.total_wage, neo.total_wage)
print(ryan.workplace, neo.workplace)
print(PartTimer.total_part_timers)

print(ryan.calc_wage(4))
print(neo.calc_wage(2))

print(neo.calc_wage(2, 10000))


print('\n🟦 연습 Taxi 클래스 설계')

# '택시'에는 승객들에게 공통적으로 적용되는 자료
# - 택시 요율 (거리당 요금)  : 700 ( 거리 1km 당 요금 )
# - 기본 요금 : 3000
# - 최초 기본 주행 거리 : 2km

# 택시 객체 생성시 승객별로 돈과, 거리를 받아서 생성

# 거리에 따른 요금 계산 메소드 정의
# 거리에 따른 잔돈 계산 메소드 정의

# 기본요금 : 3000
# 기본주행거리 : 2 km
# 거리당 요율 : 700  (거리 1km당 요금)

"""
passenger1 = Taxi(20000, 1)   # 20000원을 가지고 거리 1km 이동하는 경우

#passenger1 의 비용은 ? → 3000
#passenger1 의 잔돈은 ? → 17000

print(passenger1.calc_cost(), passenger1.get_change())


passenger2 = Taxi(30000, 10)   # 30000원을 가지고 거리 10km 이동하는 경우
# passenger2 의 비용은 ? → 8600
# passenger2 의 잔돈은 ? → 21400
print(passenger2.calc_cost(), passenger2.get_change())

"""

class Taxi:
    """Taxi 클래스는 승객이 가야할 거리와 가진돈을 입력받아, 요금계산, 잔돈계산및 출력"""

    distance_cost = 700
    default_cost = 3000
    min_distance = 2

    def __init__(self, price, distance):
        """money 만큼의 돈을 내고 distance 만큼 이동하는 승객이 탄 Taxi객체 생성"""
        self.price = price
        self.distance = distance
        self.cost = 0

    def calc_cost(self):
        """택시요금계산"""
        if self.distance <= Taxi.min_distance:
            self.cost = Taxi.default_cost
        else:
            self.cost = Taxi.default_cost + ((self.distance - Taxi.min_distance) * Taxi.distance_cost)

        return self.cost

    def get_change(self):
        """현재 가진 돈에서 택시계산 요금을 제외한 남은 금액(거스름돈)"""
        return self.price - self.cost


passenger1 = Taxi(20000, 1)

print(f'passenger1 의 비용은 ? → {passenger1.calc_cost()}')
print(f'passenger1 의 잔돈은 ? → {passenger1.get_change()}')

passenger2 = Taxi(30000, 10)

print(f'passenger2 의 비용은 ? → {passenger2.calc_cost()}')
print(f'passenger2 의 잔돈은 ? → {passenger2.get_change()}')


print('\n' * 3)



