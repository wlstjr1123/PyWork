# main 로직 작성

# 사용자 UI. 애플리케이션의 입출력


from inventory import Inventory
from inventorydb import InventoryDB
from pydantic import ValidationError

conn_info = {
    'host': 'localhost',
    'user': 'user2508',
    'password': '1234',
    'database': 'db2508',
}


class InventoryApp:
    def __init__(self):
        self.db: InventoryDB = InventoryDB()
        self.db.connect(**conn_info)
        self.db.create_table()

    def close(self):
        self.db.close()

    def choose_menu(self) -> int:
        """메뉴입력"""

        while True:
            print("""
상품정보 관리 프로그램 v1.0
---------------
[1] 입력
[2] 열람
[3] 수정
[4] 삭제
[0] 종료
---------------
선택: """, end='')

            try:
                choice = int(input())
                if choice not in [0, 1, 2, 3, 4, 5]:
                    print('선택하신 번호의 항목은 존재하지 않습니다. 재입력해주십시오.')
                    continue

                return choice
            except ValueError as e:
                print('잘못 입력했습니다 다시 입력해주세요')

    def show_list(self):
        print('모든 아이템 항목을 출력합니다.')
        print('id   name     price     count   time')

        for item in self.db.list():
            print(self.to_str(item))

    # Inventory 를 목록 출력시 필요한 문자열 포맷
    def to_str(self, item: Inventory) -> str:
        return ('------------------------------\n'
                + f'{item.id} | {item.name} | {item.price}원 | {item.stock}개 | {item.reg_date.strftime("%Y-%m-%d %H:%M:%S")}')

    def create_inventory(self):
        print("아이템 항목 입력을 시작합니다.")
        item = self.input_item()  # -> Inventory
        if item:
            self.db.save(item)  # INSERT 저장

    def input_item(self):
        print("아이템 이름을 입력해주세요.")
        name = input()
        print("아이템 가격을 정해주세요.")
        price = input()
        print("몇 개 등록하시겠습니까?")
        stock = input()

        try:
            item = Inventory(name=name, price=price, stock=stock)
            return item
        except ValidationError as e:
            for err in e.errors():
                print(err['ctx']['error'].args[0])

            return None # 실패하면 None


def main():
    app = InventoryApp()  # 앱 생성

    try:
        while True:
            menu_choice = app.choose_menu()

            match menu_choice:
                case 0:  # 종료
                    print('프로그램을 종료합니다')
                    break
                case 1:  # 입력
                    app.create_inventory()

                case 2:  # 열람
                    app.show_list()

                case 3:  # 수정
                    # app.update_inventory()
                    ...

                case 4:  # 삭제
                    # app.delete_inventory()
                    ...

    except Exception as e:
        print('💢', e)
    finally:
        app.close()  # 앱 종료


if __name__ == "__main__":
    main()
    # 다른건 작성하지 말구..