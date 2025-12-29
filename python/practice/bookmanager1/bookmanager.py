# main 로직 작성
from unittest import case

from soupsieve.css_types import pickle_register

# 사용자 UI. 애플리케이션의 입출력
from bookdb import BookDB
from book import Book, BookError
from pydantic import ValidationError
from datetime import datetime, date

conn_info = {
    'host': 'localhost',
    'user': 'user2508',
    'password': '1234',
    'database': 'db2508',
}

class BookApp:
    def __init__(self):
        self.book_db: BookDB = BookDB()
        self.book_db.connect(**conn_info)
        self.book_db.create_table()

    def menu_info(self):
        print('도서관리 v1.0')
        print('------------------')
        print('[1] 입력')
        print('[2] 목록 [21]번호↓ [22]번호↑ [23]제목↓ [24]제목↑ [25]가격↓ [26]가격↑ [27]출판일↓ [28]출판일↑')
        print('[3] 수정')
        print('[4] 삭제')
        print('[0] 종료')
        print('------------------')
        print('선택:')

    def app_start(self):
        while True:
            self.menu_info()
            select = input().strip()

            match select:
                case '0':
                    break
                case '1':
                    self.data_input(select)
                case '2':
                    self.data_read_all()
                case '3':
                    self.data_modify(select)
                case '4':
                    self.data_delete()
                case '21':
                    self.data_read_all_sorted('no', 'asc')
                case '22':
                    self.data_read_all_sorted('no', 'desc')
                case '23':
                    self.data_read_all_sorted('title', 'asc')
                case '24':
                    self.data_read_all_sorted('title', 'desc')
                case '25':
                    self.data_read_all_sorted('price', 'asc')
                case '26':
                    self.data_read_all_sorted('price', 'desc')
                case '27':
                    self.data_read_all_sorted('publishedAt', 'asc')
                case '28':
                    self.data_read_all_sorted('publishedAt', 'desc')
                case _:
                    print('선택하신 번호의 항목은 존재하지 않습니다. 재입력해주십시오.\n')

    def data_info_book_num(self):
        print('책 삭제')
        book_num = None
        while True:
            book_num = input('삭제할 책번호 를 입력하세요:').strip()

            try:
                Book.no_validator(book_num)
                duplicate = self.book_db.search_id(book_num)

                if duplicate[1] <= 0:
                    raise BookError("책번호가 존재하지 않습니다.")

                break
            except BookError as e:
                print(e)
        return book_num

    def data_info_input(self, menu):
        match menu:
            case '1':
                print('책 정보를 입력합니다')
            case '3':
                print('책 정보 수정')

        book_num = None
        book_title = None
        book_price = None
        book_date = None
        while True:
            book_num = None

            match menu:
                case '1':
                    book_num = input('책 번호 입력 (알파벳1자리 + 숫자4자리 형식):').strip()
                case '3':
                    book_num = input('수정할 책번호 를 입력하세요:').strip()

            try:
                Book.no_validator(book_num)
                duplicate = self.book_db.search_id(book_num)

                match menu:
                    case '1':
                        if duplicate[1] > 0:
                            raise BookError("동일한 책 번호가 존재합니다.")
                    case '3':
                        if duplicate[1] <= 0:
                            raise BookError("책번호가 존재하지 않습니다.")

                break
            except BookError as e:
                print(e)

        while True:
            book_title = input('책 제목 입력:').strip()

            try:
                Book.title_validator(book_title)
                break
            except BookError as e:
                print(e)

        while True:

            try:
                book_price = int(input('가격 입력(0이상 정수):').strip())
                Book.price_validator(book_price)
                break
            except BookError as e:
                print(e)
            except ValueError as e:
                print('잘못된 입력입니다')

        while True:

            try:
                str_date = str(input('출판일입력(yyyy-MM-dd):').strip())

                dt = datetime.strptime(str_date, '%Y-%m-%d')
                book_date = dt.date()

                Book.published_at_validator(book_date)
                break
            except BookError as e:
                print(e)
            except ValueError as e:
                print('잘못된 입력입니다')

        try:
            item = Book(no=book_num, title=book_title, price=book_price, publishedAt=book_date)
            return item
        except ValidationError as e:
            for err in e.errors():
                print(err['ctx']['error'].args[0])

            return None


    def data_read_all(self):
        result  = self.book_db.search_all()
        len = self.book_db.search_len()

        print(f'{'Uid':>{len['no']+1}}| {'Title':<{len['title']+10}}|{'Price':>{len['price']+5}}| {'Publicattion':<{len['publishedAt']+4}}')
        for item in result:
            print(f"{item.no:>{len['no']+1}}| {item.title:<{len['title']+10}}|{format(item.price, ','):>{len['price']+5}}| {item.published_at.strftime('%Y-%m-%d'):<{len['publishedAt']+4}}")

    def data_read_all_sorted(self, sort_key, sort_order):
        result  = self.book_db.search_all_sorted(sort_key, sort_order)
        len = self.book_db.search_len()

        print(f'{'Uid':>{len['no']+3}}| {'Title':<{len['title']+10}}|{'Price':>{len['price']+5}}| {'Publicattion':<{len['publishedAt']+4}}')

        for item in result:
            print(f"{item.no:>{len['no']+1}}| {item.title:<{len['title']+10}}|{format(item.price, ','):>{len['price']+5}}| {item.published_at.strftime('%Y-%m-%d'):<{len['publishedAt']+4}}")

    def data_input(self, select):
        item = self.data_info_input(select)

        if item:
            result = self.book_db.insert(item)
            if result[1] > 0:
                print('데이터가 입력되었습니다\n')
            else:
                print('데이터 입력 오류\n')

    def data_modify(self, select):
        item = self.data_info_input(select)

        if item:
            result = self.book_db.update(item)
            if result[1] > 0:
                print('수정되었습니다.\n')
            else:
                print('데이터 수정 오류\n')

    def data_delete(self):
        book_num = self.data_info_book_num()

        if book_num:
            result = self.book_db.delete(book_num)
            if result[1] > 0:
                print('삭제하였습니다\n')
            else:
                print('데이터 삭제 오류\n')


    def close(self):
        self.book_db.close()

def main():
    bookApp = BookApp()

    try:
        bookApp.app_start()
    except Exception as e:
        print(e)
    finally:
        bookApp.close()




if __name__ == "__main__":
    main() # 애플리케이션은 main() 만 호출하는 것으로 동작하게 합니다.
           # 여기에 다른 코드 추가하지 마세요

           