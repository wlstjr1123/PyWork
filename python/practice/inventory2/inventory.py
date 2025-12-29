# Inventory 도메인 정의

# 다루고자 하는 데이터객체 표현. (Model)

from typing import Optional
from pydantic import BaseModel, field_validator, ValidationError, Field
from datetime import datetime


# SELECT 읽어올때도 사용
# INSERT 할때도 사용 <- name, price, stock
# UPDATE 할때 사용 <- name, price, stock, id
class Inventory(BaseModel):
    id: Optional[int] = None
    name: str
    price: int
    stock: int = 0
    reg_date: Optional[datetime] = Field(None, alias="regDate", validation_alias="regDate", serialization_alias="regDate")

    # Inventory 생성시 name 값 세팅될때 자동호출되어 검증시도
    # 예외 발생하면 ValidationError  를 raise 함
    @field_validator("name")
    def name_must_not_be_empty(name):  # field_validator 붙은 함수는 클래스 메소드 이어야 함.
        # print(f'🏈 name_must_not_be_empty(name={name}) 호출')

        if not name.strip():
            raise ValueError("ERR-2]문자열오류 insert() 이름이 입력되지 않았습니다")

        return name  # 실제 세팅될 값은 리턴해주어야 한다

    @field_validator("price")
    def price_must_be_gte_0(price):
        # print(f'🏐 price_must_be_gte_0(price={price}) 호출')
        if price < 0:
            raise ValueError("ERR-4]가격 오류 insert() 가격에 정상적인 입력이 되지 않았습니다.:")
        return price

    # 동작테스트


if __name__ == "__main__":
    try:
        item = Inventory(id=1, name='aaa', price=10000, stock=10, reg_date=datetime.now())
        print(item)

        item = Inventory(name='bbb', price=10000, stock=10, reg_date=datetime.now())
        print(item)

        item = Inventory(name='라온', price=200, reg_date=datetime.now())
        print(item)

        item = Inventory(name='로켓', price=9999)
        print(item)

        # print(Inventory(name='  ', price=7676))
        # print(Inventory(name='  ', price=-3))

    # pydantic에서 field_validator를 사용해 검증할 때 ValueError를 발생시키면,
    # 그 에러는 ValidationError 안에 모여서 출력됩니다.
    # 따라서 단순히 raise ValueError("메시지") 한 것만으로는 예외가 그대로 밖으로 튀어나오지 않고, 최종적으로
    # ValidationError에 포함되어 출력됩니다.

    except ValidationError as e:
        print('💥', e)
        print(e.errors())
        # list 형태의 구조화된 정보
        # [
        #     {
        #         'type': 'value_error',
        #         'loc': ('age',),
        #         'msg': '나이는 음수가 될 수 없습니다',
        #         'input': -1,
        #     }
        # ]
        for err in e.errors():
            print(err['msg'])
            print(err['ctx']['error'].args[0])
