from django.test import TestCase
from board.models import Board

# Create your tests here.
# Django ORM 자체에는 직접적인 pagination 기능이 없지만,
# Django 프레임워크는 pagination을 지원하기 위한 전용 클래스인 Paginator 와 Page 를 제공합니다.
# 이 클래스는 django.core.paginator 모듈에 있으며, ORM 쿼리셋과 함께 사용할 수 있습니다.

class MyTests(TestCase):

    def test_pagination(self):

        from django.core.paginator import Paginator

        objects = ['강대광', '강민경', '김동완', '김용찬', '문승신', '박소윤', '안희원', '오경택', '유현석']
        p = Paginator(objects, per_page=2) # 한 페이지당 2개씩 보여주는 Paginator 설정
        print(p)
        print('🐉 p.count=', p.count) # 데이터 개수
        print('🐉 p.num_pages=', p.num_pages) # 페이지 개수
        print('🐉 p.page_range=', p.page_range) # page range iterator: range(1, 6) 첫 페이지가 '1'

        page = p.page(1) # 1 페이지. -> Page 객체 리턴
        print('👌', type(page))
        print('👌 page1=', page)
        print('👌 len()=', len(page))
        print('👌 .object_list', page.object_list)
        
        page = p.page(2)
        print('🐶 .has_next()', page.has_next())
        print('🐶 .has_previous()', page.has_previous())
        print('🐶 .has_other_pages()', page.has_other_pages())
        print('🐶 .next_page_number()', page.next_page_number())
        print('🐶 .previous_page_number()', page.previous_page_number())
        print('🐶 .start_index()', page.start_index())  # 페이지의 첫번째 데이터 index (1-base★)
        print('🐶 .end_index()', page.end_index())

        # p.page(5)  # 없는 page ?  django.core.paginator.EmptyPage: 해당 페이지에 결과가 없습니다.
        # p.page(0)  django.core.paginator.EmptyPage: 페이지 번호가 1보다 작습니다.
        #        ※ get_page(n) 과는 다르다!
        #           get_page(5) => 마지막 Page 객체를 리턴한다.
        print(p.page(5).object_list)

        # p.page(6) 에러
        print(p.get_page(6).object_list) # 마지막 page 객체 리턴
        print(p.get_page(2).number)

    def double_up(self):
        qs = Board.objects.all()

        for post in qs:
            print(post)