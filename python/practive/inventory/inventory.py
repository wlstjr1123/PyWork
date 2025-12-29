# Book 도메인 정의
# TODO
from unittest import case

from inventorydb import InventoryDB

# inventory 하나를 표현
class Inventory:
    def __init__(self):
        self.db = InventoryDB()
        self.db.connect()
        self.create_db()

    def create_db(self):
        self.db.create_table()

    def inventory_start(self):
        print('상품정보 파일을 읽어왔습니다.')

        while True:
            self.info()
            select = input().strip()
            match  select:
                case '1':
                    self.insert_item()
                case '2':
                    self.search_item()
                case '3':
                    self.update_item()
                    pass
                case '4':
                    self.delete_item()
                    pass
                case '0':
                    break
                case _:
                    print('선택하신 번호의 항목은 존재하지 않습니다. 재입력해주십시오.')

    def info(self):
        print('상품정보 관리 프로그램 v1.0')
        print('---------------')
        print('[1] 입력')
        print('[2] 열람')
        print('[3] 수정')
        print('[4] 삭제')
        print('[0] 종료')
        print('---------------')
        print('선택:')

    def search_item(self):
        result = self.db.search_all()

        print('모든 아이템 항목을 출력합니다.')
        print('id       name        price       count       time')
        if not (result is None):
            for item in result:
                print(f"{item['id']} | {item['name']} | {item['price']} | {item['stock']} | {item['regDate']}")

        print()

    def insert_item(self):
        print('아이템 항목 입력을 시작합니다.')
        print('아이템 이름을 입력해주세요.')
        name = input().strip()
        print('아이템 가격을 정해주세요.')
        price = input().strip()
        print('몇 개 등록하시겠습니까?')
        stock = input().strip()
        try:
            self.db.insert(name, price, stock)
        except ValueError as e:
            print(e)
        except NameError as e:
            print(e)
        finally:
            print()

    def update_item(self):
        print('선택한 항목의 상품의 내용을 변경합니다.')
        print('변경할 상품 id를 입력해주세요')
        id = input().strip()
        try:
            resultValue = self.db.search_item(id)
        except ValueError as e:
            print(e)
            print()
            return


        if (len(resultValue) == 0):
            print('선택한 항목은 다음과 같습니다.')
            print(f'ERR-3]ID오류 존재하지 않는 id: {id}')
            return

        for d in resultValue:
            print(f"{d['id']} | {d['name']} | {d['price']} | {d['stock']} | {d['regDate']}")

        print('상품명을 입력해주세요.')
        name = input().strip()
        print('가격을 입력해주세요.')
        price = input().strip()
        print('개수를 입력해주세요.')
        stock = input().strip()


        try:
            result = self.db.update(id, name, price, stock)
            print('성공 여부:', result[2])
        except ValueError as e:
            print(e)
        except Exception as e:
            print("알수 없는 에러")
        finally:
            print()

    def delete_item(self):
        print('선택한 항목의 상품을 삭제 합니다.')
        print('삭제할 상품 id를 입력해주세요')
        delete_id = input().strip()

        result = self.db.delete(delete_id)
        if (result[2] == 0):
            print(f'ERR-3]ID오류 존재하지 않는 id: {id}')
            print()
            return
        print('성공 여부:', result[2])
        print()

    def db_close(self):
        self.db.close()


