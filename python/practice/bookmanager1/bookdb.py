# 데이터베이스 제어 (데이터소스) 객체 작성

import logging
import pymysql
import pymysql.cursors

from book import Book

class BookDB:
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

    def create_table(self):
        sql = """
            CREATE TABLE IF NOT EXISTS exam_book (
                no VARCHAR(5) PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                price INT DEFAULT 0 CHECK(price >= 0),
                publishedAt DATE NOT NULL
            );
        """

        self.execute(sql)

    def search_id(self, title):
        sql = "SELECT * FROM exam_book WHERE no = %s"
        result = self.execute(sql, title)
        return result

    # 전체 목록
    def search_all(self) -> list[Book]:
        sql = "SELECT * FROM exam_book"

        returnValues = []
        result = None
        cursor = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            result = cursor.fetchall()
        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            if cursor is not None:
                cursor.close()
            for row in result:
                item = Book(**row)
                returnValues.append(item)

        return returnValues

    def search_all_sorted(self, sort_key, sort_order='ASC') -> list[Book]:
        sql = f"SELECT * FROM exam_book ORDER BY {sort_key} {sort_order}"
        returnValues = []
        result = None
        cursor = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            result = cursor.fetchall()
        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            if cursor is not None:
                cursor.close()
            for row in result:
                item = Book(**row)
                returnValues.append(item)

        return returnValues

    def search_len(self):
        sql = ("SELECT max(LENGTH(no)) as no, max(LENGTH(title)) as title, "
                "max(LENGTH(price)) as price, max(LENGTH(publishedAt)) as publishedAt "
               "FROM exam_book")
        returnValues = []
        result = None
        cursor = None
        try:
            cursor = self.conn.cursor()
            cursor.execute(sql)
            result = cursor.fetchone()
        except Exception as e:
            logging.error(e.__class__.__name__, e)
        finally:
            if cursor is not None:
                cursor.close()
            returnValues = result

        return returnValues

    def insert(self, book_item: Book):
        sql = "INSERT INTO exam_book(no, title, price, publishedAt) VALUES (%s, %s, %s, %s)"
        result = self.execute(sql, book_item.no, book_item.title, book_item.price, book_item.published_at)
        return result

    def update(self, book_item: Book):
        sql = "UPDATE exam_book SET title = %s, price = %s, publishedAt = %s WHERE no = %s"
        result = self.execute(sql, book_item.title, book_item.price, book_item.published_at, book_item.no)
        return result

    def delete(self, book_num):
        sql = "DELETE FROM exam_book WHERE no = %s"
        result = self.execute(sql, book_num)
        return result

    def execute(self, sql, *args):
        last_row_id = -1
        row_count = -1
        cursor = None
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

    # DB연결 닫기
    def close(self):
        if self.conn is None:
            return

        self.conn.close()
        self.conn = None

# ↓동작테스트용 코드
if __name__ == "__main__":
    ...