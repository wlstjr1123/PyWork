# 데이터 베이스 제어를 위한 모듈
import pymysql
import logging
import pymysql.cursors

class Database:

    def __init__(self):
        self.conn = None  

    def create_table(self):
        sql = """
            CREATE TABLE IF NOT EXISTS users (
                uid INT(11) NOT NULL AUTO_INCREMENT PRIMARY KEY,
                password VARCHAR(255) NOT NULL,
                created_at DATETIME NOT NULL
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8
        """

        self.execute(sql)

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
        print('DB connect 성공')

    # DB연결 닫기
    def close(self):
        if self.conn is None:
            return
        
        self.conn.close()
        self.conn = None
        print('DB connection closed!')

    # DDL, DML 구문 실행
    def execute(self, sql):
        
        last_row_id = -1
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            self.conn.commit()
            last_row_id = cursor.lastrowid
        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            cursor.close()
            return last_row_id


    # SELECT 구문 실행 - 1개의 ROW 리턴 (dict 형태로 리턴)
    def select_one(self, sql):
        result = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            result = cursor.fetchone()
            # print(result, type(result)) # 확인용

        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            cursor.close()
            return result
        
    # SELECT 실행후 전체 row 들 불러옴
    def select_all(self, sql):
        result = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            result = cursor.fetchall() # -> list[dict]

        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            cursor.close()
            return result
        

print('\n' * 15, '🟨 프로그램 종료')


































