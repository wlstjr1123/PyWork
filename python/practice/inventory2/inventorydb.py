# 데이터베이스(데이터 소스) 제어 객체 작성

import logging
import pymysql
import pymysql.cursors
from inventory import Inventory


class InventoryDB:
    def __init__(self):
        self.conn = None

        # DB 연결

    def connect(self, host, user, password, database, port=3306):
        if self.conn != None:
            return

        self.conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            charset="utf8",
            cursorclass=pymysql.cursors.DictCursor,  # SELECT 결과를 dict 형태로 받아로려면 꼭 설정
        )

    # DB연결 닫기
    def close(self):
        if self.conn is None:
            return

        self.conn.close()
        self.conn = None

        # DDL, DML 구문 실행

    def execute(self, sql, *args):
        last_row_id = -1
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, args)
            self.conn.commit()
            row_count = cursor.rowcount
            last_row_id = cursor.lastrowid
        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            cursor.close()
            return last_row_id, row_count

    # SELECT 구문 실행 - 1개의 ROW 리턴 (dict 형태로 리턴)
    def select_one(self, sql, *args) -> dict:
        result = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, args)
            result = cursor.fetchone()

        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            cursor.close()
            return result

    # SELECT 실행후 전체 row 들 불러옴
    def select_all(self, sql, *args):
        result = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql, args)
            result = cursor.fetchall()  # -> list[dict]

        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            cursor.close()
            return result

    # 테이블 생성
    def create_table(self):
        sql = """
              CREATE TABLE IF NOT EXISTS exam_inventory \
              ( \
                  id \
                  INT \
                  PRIMARY \
                  KEY \
                  AUTO_INCREMENT, \
                  name \
                  VARCHAR \
              ( \
                  200 \
              ) NOT NULL,
                  price INT NOT NULL CHECK \
              ( \
                  price \
                  >= \
                  0 \
              ),
                  stock INT DEFAULT 0,
                  regDate DATETIME DEFAULT now \
              ( \
              )
                  ) \
              """
        self.execute(sql)

    # -------------------------------------------
    # 생성 <- Inventory(name, price, stock)
    #    리턴값 : 생성된 row => Inventory
    def save(self, item: Inventory) -> Inventory:
        sql = "INSERT INTO exam_inventory(name, price, stock) VALUES (%s, %s, %s)"
        last_row_id, row_count = self.execute(sql, item.name, item.price, item.stock)
        return self.find_by_id(last_row_id)

    # 특정 id Inventory 읽어오기
    def find_by_id(self, id: int) -> Inventory:
        sql = "SELECT id, name, price, stock, regDate as reg_date FROM exam_inventory WHERE id = %s"
        result = self.select_one(sql, id)  # dict 형태.  없으면 None 리턴
        # print('🌝result = ', result)
        if not result: return result

        item = Inventory(**result)
        return item

    # 특정 id Inventory 수정

    # 특정 id Inventory 삭제

    # 전체 목록
    def list(self) -> list[Inventory]:
        sql = "SELECT id, name, price, stock, regDate as reg_date FROM exam_inventory ORDER BY id"

        result = []
        # list[dict] -> list[Inventory]
        for row in self.select_all(sql):
            item = Inventory(**row)
            result.append(item)

        return result


# 🟦 동작 테스트
if __name__ == "__main__":
    db = InventoryDB()
    db.connect(host='localhost', user='user2508', password='1234', database='db2508')
    db.create_table()

    item = db.save(Inventory(name='장갑', price=25000, stock=120))
    print(item)

    # print(db.find_by_id(1))

    print()
    for item in db.list():
        print(item)

    db.close()





