import email

print('\n🟦 타입 힌트 (Type Hint)')
# 공식: https://docs.python.org/3/library/typing.html

# 파이썬은 동적 타이핑(dynamic typing) 언어다,
#   변수 타입을 명시적으로 선언하지 않아도 프로그램이 실행될 수 있는 유연성을 가지고 있습니다.
#   그러나 이러한 유연성은 코드의 가독성과 유지 보수, 에러 발견에 어려움을 초래할 수도 있다.

#   이런 문제를 해결하기 위해 파이썬 3.5부터 도입된 '타입 어노테이션'은
#   변수와 함수의 반환값, 인자의 타입을 명시적으로 지정할 수 있게 한다.


# [장점]
#   가독성: 타입 정보를 명시하면 코드를 처음 접하는 사람들도
#         함수의 동작이나 변수의 역할을 쉽게 이해할 수 있습니다.
#   에러 예방: 명시적인 타입 정보를 제공함으로써 개발자들은
#         미리 잘못된 타입 사용에 대한 문제를 인식하고 수정할 수 있습니다.
#   향상된 도구 지원: 타입 어노테이션을 사용하면 통합 개발 환경(IDE) 등의 도구가
#         더 정확한 자동 완성, 코드 검사 등을 제공할 수 있습니다.
#   문서화: 타입 정보를 포함하면 주석이나 별도의 문서를 작성하지 않아도
#         함수의 인터페이스를 이해하기 쉽습니다.

# [단점]
#    추가적인 작업: 타입 정보를 작성하는 데 시간과 노력이 필요.
#          특히 복잡한 프로젝트의 경우, 타입 정보를 유지하는 데 추가적인 비용이 발생할 수 있다.
#
#     가독성 저하: 많은 양의 타입 정보가 코드에 포함될 경우, 코드가 지나치게 복잡해 보일 수 있다.


# <<결론>>
#   타입 어노테이션은 프로그래머의 선택에 따라 적용할 수 있는 선택적 기능입니다.
#   프로젝트의 요구사항과 개발자들의 선호에 따라 타입 어노테이션을 도입할지 여부를 결정할 수 있습니다.
#   전체적으로 타입 어노테이션은 코드의 가독성, 안정성 및 유지 보수성을 향상시키는데 도움이 됩니다.

print('\n🟦 변수 선언시 type hint')
age: int = 25
height: float = 1.8
is_adult: bool = True
name: str = 'John Doe'

# type hint 는 강제 되는 건 아니다!
age = "박한별" # 에러 아니다.
print(type(age))

print('\n🟦 collection item 타입 힌트')
# 파이썬 3.9 이상에선  컬렉션 item 에 대한 타입 힌트 가능. bracket 사용!
# For collections on Python 3.9+, the type of the collection item is in brackets

x: list[int] = [1, 2, 3, '박한별']
x: set[int] = {6, 7}

# dict[key 타입, value 타입]
x: dict[str, float] = {'price': 10.5, 'weight': 3.2}

# 고정된 size 의 tuple 의 경우.  모든 element 들의 타입들 명시 가능
x: tuple[int, str, float] = (3, 'yes', 7.5) # Python 3.9+

# 가변길이의 tuple 의 경우 , 타입을 한개 명시, ... 사용
x: tuple[int, ...] = (1, 2, 3)

print("\n🟦typing 모듈")
# 파이썬 <=3.8 에서는 collection타입은 대문자로 표기되었고, 이는 typing 모듈에서 import 된 타입들이다

from typing import List, Set, Dict, Tuple, ClassVar

x: List[int]

x: List[int] = [1]
x: Set[int] = {6, 7}
x: Dict[str, float] = {"field": 2.0}
x: Tuple[int, str, float] = (3, "yes", 7.5)
x: Tuple[int, ...] = (1, 2, 3)

print('\n😊 Union, Optional')
from typing import Union, Optional

# int 혹은 str 원소 '|' (파이썬 3.10)
x: list[int | str] = [3, 5, '모카', '로켓']

# 그 이전버젼의 파이썬에선
x: list[Union[int, str]] = [3, 5, '모카', '로켓']

print('\n😊 함수 와 type hint')

from typing import Any

# 타입힌트가 없는 경우는 'Any'타입 (동적타입)으로 다루어짐
def my_func(a: Any) -> Any:
    return a

def plus(num1: int, num2: int) -> int:
    return num1 + num2

print(plus(10, 20))
print(plus(1.1, 2.2))

# 리턴값 없는 경우 -> None
def show(value: str, excitement: int = 10) -> None:
    print(value + "!" * excitement)

show('박', 4)
show('한', 8)
show('별')

# lambda 에는 type hint ❌불가❌
# lambda a: int, b: float : a + b -> float

print('\n🟦 함수타입에 대한 type hint')
from collections.abc import Callable, Iterator

# Callable[[매개변수 타입들..], 리턴타입]

x: Callable[[int, float], float] = lambda a, b: a + b

def register(callback: Callable[[str], int]):
    ...

def func_a(param1: str) -> int:
    return len(str)

register(func_a)

def func_b(param1: int, param2: int) -> None:
    ...

register(func_b)  # warning

print('\n😊 함수타입에 대한 type hint')

class BankAccount:
    def __init__(self, account_name: str, initial_balance: int = 0) -> None:
        # instance 변수들의 타입은, type hint 가 있는 매개변수가 대입될때 type hint가 유추됨
        self.account_name = account_name
        self.balance = initial_balance
        self.audit_log: list[str] = [] # 그렇지 않은 경우는 인스턴스 변수의 type hint 를 주자

    # self 는 type hint 생략함
    def deposit(self, amount: int) -> None:
        self.balance += amount

    def withdraw(self, amount: int) -> None:
        self.balance -= amount

account = BankAccount("Alice", 400)

def transfer(src: BankAccount, dst: BankAccount, amount: int) -> None:
    src.withdraw(amount)
    dst.deposit(amount)

# 클래스 변수, ClassVar

from typing import ClassVar

class Car:
    seats: ClassVar[int] = 4
    passengers: ClassVar[list[str]] # 초기값을 안줘도 된다!??

print(Car.seats)
# print(Car.passengers)

Car.passengers = ['고양이', '강아지']

class Car:
    seats: int = 4
    passengers: list[str] = []

print('-' * 20)

print('\n🟨 Pydantic')

# Python 애플리케이션에서 데이터 유효성 검사를 쉽게 할 수 있도록 돕는 라이브러리이다.
# 기존의 데이터 검증 도구와 비교했을 때 직관적이고, 성능이 뛰어나며, 유연하게 사용

# 설치 : pip install pydantic
#    (colab 에는 기본 설치)

#  Python 타입 힌팅(Type Hinting)을 적극 활용하여 데이터의 유효성을 검사한다.
#  주어진 데이터가 유효하지 않으면 명확한 오류 메시지를 반환하며, 이를 통해 데이터 검증이 자연스럽게 이루어진다

# Pydantic의 주요 특징
#   타입 유효성 검사(Type Validation): 모델에 정의된 데이터 타입에 따라 자동으로 유효성을 검사.
#   자동 형 변환: 전달된 데이터가 정의된 타입과 일치하지 않을 경우 가능한 범위 내에서 자동으로 형 변환을 시도한다.
#   필드의 기본값 지원: 필드에 기본값을 설정하여 사용자가 데이터를 제공하지 않더라도 유효한 모델을 만들 수 있다.
#   복잡한 데이터 구조 지원: Pydantic은 리스트, 딕셔너리, 중첩된 모델과 같은 복잡한 데이터 구조를 지원한다.

# 기본적인 사용 방법 => BaseModel 클래스를 상속하여 모델을 정의

# Python + pedantic => pydantic

from pydantic import BaseModel

# BaseModel 구현
class User(BaseModel):
    id: int
    name: str
    email: str

user_data = {
    'id': '123', # str 으로 제공된 값도 int로 자동 형변환 해줌.
    'name': 'John Doe',
    'email': 'john.doe@mail.com'
}

print(User(**user_data)) # __init__ 와 __str__ 도 제공됨

print(user := User(id='777', name='Mike', email='Mike@mail.com'))

print(user.id, type(user.id))

user_data = {
    'id': 'abc',
    'name': 'John Doe',
    'email': 'john.doe@example.com'
}

# user = User(**user_data) # Validatation Error

print('\n🟦 필드설정, 필수,기본값,Optional,Field')
# 일반적으로 Pydantic 모델의 필드는 다음과 같이 정의

# ■ 기본값 제공: field_name: str = "default_value"
#    - 이 경우 필드는 '선택적(optional)', 제공된 기본값을 가집니다.

# ■ 기본값 없음 (필수): field_name: str
#    - 이 경우 필드는 '필수'. 값을 제공하지 않으면 Pydantic은 유효성 검사 오류를 발생시킵니다.

# ■  Optional과 함께 사용: field_name: Optional[str] = None
#   - 이 경우 필드는 '선택적', 명시적으로 None을 기본값으로 가집니다.

# ■ Field와 함께 default 제공: field_name: str = Field(default값)
#    - 이 경우 필드는 '선택적', 제공된 기본값을 가집니다.

# ■ Field와 함께 '...' 사용: field_name: str = Field(...)
#    - 이 경우 필드는 '필수'.
#    - ... 는 "기본값 없음" 또는 "값이 명시적으로 제공되어야 함"을 나타내는 Pydantic의 특별한 상수로 작동.

from typing import Optional
from pydantic import BaseModel, Field

class User(BaseModel):
    id: int # 필수 요소
    name: str = '박한별' # 기본값 설정. 객체 생성시 name 값은 optional
    age: Optional[int] = None # optional, 기본값 None
    grade: Optional[int] # 필수
    address: str = Field('역삼동') # optional, 기본값
    nick: str = Field(...) # 필수


print(User(id=2, name='로켓', grade=3, nick='발사'))
# print(User(name='로켓')) # 에러
# print(User(id=None, grade=None)) # Optional 만 None 허용.
print(User(id=9, name='먼지', grade=4, address='강남', nick='발사'))
# print(User(id=9, name='먼지', grade=4, address=None)) # 에러

# ------------------------------------------------------

# JSON Schema

# Custom validator
