# 데이터베이스 제어 객체 작성
#  TODO
from webbrowser import Opera

import pymysql
import pymysql.cursors
from dotenv import load_dotenv
import os

class InventoryDB:
    def __init__(self):
        self.conn = None
        load_dotenv('../../.env')


    def create_table(self):
        sql = """
            CREATE TABLE inventory (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL CHECK (LENGTH(name) > 0),
                price INT NOT NULL CHECK(price > 0),
                stock INT DEFAULT 0,
                regDate DATETIME DEFAULT now()
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8
        """

        result = self.execute(sql)
        if result[0] > -1:
            print('DB 테이블을 생성하였습니다.')
        else:
            if result[1] == 1050:
                print('DB 테이블이 존재합니다')
            else:
                print('Error')


    # DB 연결
    def connect(self):
        if self.conn != None:
            return

        try:
            self.conn = pymysql.connect(
                host=os.getenv('db_host'),
                port=int(os.getenv('db_port')),
                user=os.getenv('db_user'),
                password=os.getenv('db_password'),
                database=os.getenv('db_database'),
                charset="utf8",
                cursorclass=pymysql.cursors.DictCursor,  # SELECT 결과를 dict 형태로 받아로려면 꼭 설정
            )
            # print('DB connect 성공')
        except Exception as e:
            print('DB connect Fail')

    def search_item(self, idValue):
        result = None
        cursor = None
        try:
            int(idValue)
        except ValueError as e:
            raise ValueError(f"ERR-3]ID오류 존재하지 않는 id: {idValue}")

        try:
            cursor = self.conn.cursor()

            sql = """
                  SELECT *
                  FROM inventory \
                  WHERE id = %s  
                  """

            cursor.execute(sql, int(idValue))
            result = cursor.fetchall()  # -> list[dict]

        except ValueError as e:
            raise ValueError(f"ERR-3]ID오류 존재하지 않는 id: {idValue}")
        except Exception as e:
            print(e.__class__.__name__, e)
        finally:
            cursor.close()
            return result

    def search_all(self):
        result = None
        cursor = None
        try:
            cursor = self.conn.cursor()

            sql = """
                  SELECT *
                  FROM inventory
                  """

            cursor.execute(sql)
            result = cursor.fetchall()  # -> list[dict]

        except Exception as e:
            print(e.__class__.__name__, e)
        finally:
            cursor.close()
            return result

    def insert(self, name, price, stock):
        sql = ''
        result = None

        self.except_check(name, price, stock)

        if stock == '':
            sql = """
                  INSERT INTO inventory (name, price)
                  VALUES (%s, %s)
                  """
            result = self.execute(sql, (name, int(price)))
        else:
            sql = """
                  INSERT INTO inventory (name, price, stock)
                  VALUES (%s, %s, %s)
                  """
            result = self.execute(sql, (name, int(price), int(stock)))

        return result

    def update(self, id, name, price, stock):
        sql = ''
        result = None
        stock = stock if stock != '' else 0

        self.except_check(name, price, stock)

        sql = ('UPDATE inventory '
               'SET name = %s, price = %s, stock = %s '
               'WHERE id = %s')

        result = self.execute(sql, (name, int(price), int(stock), int(id)))

        return result

    def delete(self, id):
        try:
            int(id)
        except ValueError as e:
            print(f'ERR-3]ID오류 존재하지 않는 id: {id}')

        sql = 'DELETE FROM inventory WHERE id = %s'
        result = self.execute(sql, int(id))

        return result

    # DDL, DML 구문 실행
    def execute(self, sql, params=None):

        last_row_id = -1

        error = 0
        cursor = None
        try:
            cursor = self.conn.cursor()

            if params is not None:
                cursor.execute(sql, params)
            else:
                cursor.execute(sql)

            self.conn.commit()
            last_row_id = cursor.lastrowid
        except pymysql.OperationalError as e:
            error = e.args[0]
        except Exception as e:
            print(e.__class__.__name__, e)
            error = e
        finally:
            count = cursor.rowcount
            cursor.close()
            return last_row_id, error, count

    def except_check(self, name='default', price=0, stock=0):
        if name == '':
            raise NameError('ERR-2]문자열오류 insert() 이름이 입력되지 않았습니다 :')

        try:
            int(price)
            if int(price) <= 0:
                raise ValueError('')
        except ValueError:
            raise ValueError('ERR-4]가격 오류 insert() 가격에 정상적인 입력이 되지 않았습니다.:')

        try:
            if not (stock == ''):
                int(stock)
        except ValueError:
            raise ValueError('ERR-4]재고 오류 insert() 재고에 정상적인 입력이 되지 않았습니다.:')


    # DB연결 닫기
    def close(self):
        if self.conn is None:
            return

        self.conn.close()
        self.conn = None