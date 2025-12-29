from django.test import TestCase, override_settings
from django.db import connection
from myapp.models import *
from pprint import pprint
import sqlparse # SQL 을 이쁘게 포맷팅
from django.core.exceptions import ObjectDoesNotExist
from datetime import date


# test.py 는 자동화된 테스트코드를 작성하기 위한 파일
# Model, View, Template, API 동작이 올바른지 검증하기 위한 파일.

# Create your tests here.

def wrap_test(func):
    def inner_func(self):
        print(f'😁 {func.__name__}: 시작')
        func(self)
        print(f'😁 {func.__name__}: 종료')

    return inner_func

class MyTests(TestCase):
    
    # 준비된 테스트 데이터를 미리 로드
    fixtures = ['test_data.json']

    def setUp(self):
        # 각 테스트 메소드가 실행되기 전에 호출됩니다.
        # 테스트에 필요한 초기 데이터를 생성하거나 상태를 설정합니다.
        print('\n💕 setUp _______________________')

    # 기본적으로 TestCase 클래스의 test***() 함수들을 test 한다.
    @wrap_test
    def test_01(self):
        print('😁 test_01()')

    # django 의 unit test 환경에선 DEBUG= 옵션이 False 로 오버라이딩 된단다..
    # SQL 로깅을 확인하려면 DEBUG=True 지정해주어야 한다
    @override_settings(DEBUG=True)
    @wrap_test
    def test_02(self):
        print('😁 test02()')
        print('👌', Student.objects.all())
        s1 = Student(s_name='두부', s_major='멍멍', s_age=5, s_gender="M", s_grade=1) # 파이썬 객체
        print('save() 전:', s1) # 파이썬 객체
        s1.save() # 파이썬 객체 -> DB 에 INSERT. 객체가 '영속화' 된다.
        print('save() 후:', s1) # 영속화된 객체, id 값도 받아온다.
        print('👌', Student.objects.all())

        s1.s_name = '먼지' # 영속화된 객체에 변경사항 발생
        s1.save() # UPDATE
        print('👌', Student.objects.all())

        s = Student(s_name='라온', s_major='개냥이', s_age='2', s_grade='4', s_gender='F')
        s.save()
        s = Student(s_name='하랑', s_major='크랑이', s_age='23', s_grade='1', s_gender='ㅡ')
        s.save()
        print('👌', Student.objects.all())

        # 한개의 데이터 읽어오기 object.get()
        s = Student.objects.get(s_name='라온') # 리턴타입은 Model
        print('🐉', s)
        print('🐉', Student.objects.get(s_age='2'))

        print('🐉', Student.objects.all()[0].s_name) # QuerySet에 index로 접근 가능

        # objects.filter() 사용 > QuerySet 리턴
        # __lt(<), __lte(<=), __gt(>), __gte(>=), __isnull, __contains, __startwith, __endwith...
        print('🐉', Student.objects.filter(s_age=5))
        print('🐉', Student.objects.filter(s_age__lt=5))
        print('🐉', Student.objects.filter(s_age__lte=5))
        print('🐉', Student.objects.filter(s_age__gt=5))
        print('🐉', Student.objects.filter(s_gender__isnull=True))
        print('🐉라', Student.objects.filter(s_name__contains='라'))

        # order_by('컬럼명'): 오름차순
        # order_by('-컬럼명'): 내림차순
        print('🐉', Student.objects.order_by('s_age'))
        print('🐉', Student.objects.order_by('-s_age'))

        print('🐉', Student.objects.filter(s_age__gt=5).order_by('-s_age'))

        # 데이터 개수
        print('🐉', Student.objects.count(), '개')

        # pk 검색 (id=, 혹은 pk=)
        print('🐉', Student.objects.get(id=3))
        print('🐉', Student.objects.get(pk=3))

        # 삭제
        # 일단 영속화된 객체로 읽어온 뒤 delete() 로 삭제
        s = Student.objects.get(id=3)
        s.delete() # DELETE

        print('🐉', Student.objects.all())

    @wrap_test
    def test_03(self):
        print('😁 test03()')
    
    def tearDown(self):
        # 각 테스트 메소드가 실행된 후에 호출
        # 주로 setUp() 에서 생성된 리소스 정리하는 용도 등으로 사용
        print('\n--- SQL Queries 목록 ---')
        # pprint(connection.queries) # 실행했었던 쿼리들 확인

        for query in connection.queries_log:
            formatted_sql = sqlparse.format(query['sql'], reindent=True, keyword_case='upper')
            print(f"✅ SQL Time: {query['time']}s\n{formatted_sql}\n")
        print(f"Total queries: {len(connection.queries)}")
        print('--- SQL Queries 종료 ---')

class BlueWhale(TestCase):
    
    def test_01(self):
        print('😍 whale_01()')

    def test_02(self):
        print('😁 whale_02()')

class ORMTests(TestCase):

    def setUp(self):
        connection.queries_log.clear() # 쿼리 목록 로그 초기화

    @override_settings(DEBUG=True)
    @wrap_test
    def test_01(self):
        # Place:Restaurant = 1:1
        p1 = Place(name = '치킨공식', address='역삼동 111')
        p1.save() # p1 은 영속화된 객체

        p2 = Place(name = "KFC", address='두부동 777')
        p2.save()

        print(list(Place.objects.all()))

        # 특정 Place 의 Restaurant 정보
        #               ↓ 참조하는 place 에 Place 영속성 객체 참조시켜야 한다.
        r1 = Restaurant(place = p1, serves_hot_dogs=False, serves_pizza=False)
        r1.save()

        # 비영속성 객체에 relation 맺는건 불가!
        # p3 = Place(name = '햄버거집', address='현석이')
        # r2 = Restaurant(place = p3, serves_hot_dogs=True, serves_pizza=False)
        # r2.save() # ValueError: save() prohibited to prevent data loss due to unsaved related object 'place'.

        print('One-To-One 접근 동작')
        print('1. Restaurant -> Place 접근')
        print("😂", r1.place)

        print('2. Place -> Restaurant 접근')
        print("😂", p1.restaurant) # Place 에 없던 필드였다! OneToOne 설정시 만들어짐!

        # print("😂", p2.restaurant) # RelatedObjectDoesNotExist: Place has no restaurant.
        # 적절한 예외 처리 필요.

        try:
            print("😂", p2.restaurant) # SELECT 쿼리 발생
        except ObjectDoesNotExist:
            print("No Restaurant info!")

        # 사전에 hasattr() 로 체크 가능
        if hasattr(p2, 'restaurant'):
            print("😂", p2.restaurant) # 동일 SELECT 쿼리 실행 안함s
        else:
            print("No Restaurant info!")

        # 대입연산자를 사용하여 relation 연결?
        r1.place = p2
        r1.save()

        print("😂", p2.restaurant) # -> KFC 의 Restaurant 정보 생겨있다.ㄴ
        print("😂", r1.place) # -> KFC로 바뀜

        # 현재 Restaurant 의 데이터 개수는?
        print("😂", 'Restaurant count =', Restaurant.objects.count(), '개')

        for obj in Restaurant.objects.all():
            print('\t😂', obj)

        # 반대 방향으로 대입하면?
        p1.restaurant = r1
        p1.save()
        print("😂", p1.restaurant)

        # relation 을 활용한 lookup query
        print("😂", Restaurant.objects.get(place=p1))
        print("😂", Restaurant.objects.get(place__pk=1))

        print("😂", Restaurant.objects.filter(place__pk=1))
        print("😂", Restaurant.objects.filter(place__name__startswith='치킨'))

        # 반대방향을 lookup query
        print("😂반대방향을", Place.objects.get(pk=1))
        print("😂", Place.objects.get(restaurant__place=p1))
        print("😂", Place.objects.get(restaurant=r1))

        # ----------------------------------
        # Restaurant:Waiter = 1:N
        # Restaurant(부모) 에 Waiter(자식) 추가
        print("😂", r1.waiters)

        # 방법1: 부모객체를 통해 자식 객체를 생성 (related_name or xxx_set 사용)
        w1 = r1.waiters.create(name="이하랑") # INSERT
        print("😂", w1)

        w2 = r1.waiters.create(name="이경진")
        print("😂", w2)

        # related_name='waiters' 사용하게 되면 related_name 으로 생성 가능

        # 방법2: 자식객체 생성시 ForeignKey 객체를 직접 지정
        w3 = Waiter.objects.create(name='먼지', restaurant=r1)
        print("😂", w3)

        # 방법3: 자식객체 생성시 ForeignKey 의 ID 만 지정
        w4 = Waiter.objects.create(name='두부', restaurant_id = 1)
        print("😂", w4)

        # Restaurant(1) -> Waiter(N) 조회
        waiters = r1.waiters.all()
        print("😂", waiters)

        # Waiter(N) -> Restaurant(1) 조회
        print("😂", w1.restaurant)

        print("😂", Waiter.objects.filter(restaurant__place__name__startswith='치킨'))




        # ----------------------------------------------------------------------
        input('▼▼ ENTER 치면 SQL문 확인...▼▼')
    
    def tearDown(self):
        print('\n--- SQL Queries 목록 ---')

        for query in connection.queries_log:
            formatted_sql = sqlparse.format(query['sql'], reindent=True, keyword_case='upper')
            print(f"✅ SQL Time: {query['time']}s\n{formatted_sql}\n")
        print(f"Total queries: {len(connection.queries)}")
        print('--- SQL Queries 종료 ---')

    @override_settings(DEBUG=True)
    @wrap_test
    def test_02(self):
        r1 = Reporter(first_name='도윤', last_name='최', email='choi@java.com')
        r1.save()
        r2 = Reporter(first_name='진석', last_name='조', email='Joe@java.com')
        r2.save()

        print('😂', Reporter.objects.all())

        a1 = Article(headline='야옹', pub_date=date(2025, 9, 1), reporter=r1)
        a1.save()

        print('😂', a1)

        # Article -> Reporter
        print('😂', a1.reporter)

        a2 = Article(headline='찹찹찹', pub_date=date(2025, 10, 1), reporter=r1)
        a2.save()
        a3 = Article(headline='멍멍멍', pub_date=date(2025, 11, 1), reporter=r2)
        a3.save()

        print('😂', Article.objects.all())

        # Reporter -> Article
        print('😂', r1.article_set.all().order_by('-id'))

        # 기존의 r1 기사를 r2 에게 reference 시키기
        r2.article_set.add(a2) # UPDATE, FK 변경

        print('😂', r2.article_set.all().order_by('-id'))

        # related lookup 쿼srticle_set.count())
        print('😂', r2.article_set.filter(headline__startswith='멍'))
        print('😂', Article.objects.filter(reporter__in=[1, 2]))

        # ON DELETE CASADE
        print('😂', r1.delete())

        # ----------------------------------------------------------------------
        input('▼▼ ENTER 치면 SQL문 확인...▼▼')

    @override_settings(DEBUG=True)
    @wrap_test
    def test_03(self):
        p1 = Publication(title="파이썬 저널")
        p1.save()

        p2 = Publication(title="대혼돈 K강의실")
        p2.save()

        p3 = Publication(title="주간 맛집")
        p3.save()

        print('⭕', list(Publication.objects.all()))

        c1 = Content(headline='이하랑은 왜 자고 있을까?')
        c1.save()

        c2 = Content(headline='승신이는 무슨 생각하고 있는가?')
        c2.save()

        c3 = Content(headline='박한별은 오늘도 자고 있겠지?')
        c3.save()

        print('ManyToMany 추가')
        c1.publications.add(p1)

        c2.publications.add(p1, p2, p3)

        # Content 에서 relate 된 Publication 을 바로 생성
        c2.publications.create(title="AI대백과사전")

        # Content:Publication = M:M
        # content -> Publication 조회
        print('😂', list(c1.publications.all()))
        print('😂', list(c2.publications.all()))

        # Publication -> Content 조회
        print('😂', list(p1.content_set.all()))

        # relation 을 따라 lookup 쿼리 가능.
        print('😂', Content.objects.filter(publications=1))
        
        print('😂', Content.objects.filter(publications=p1))
        print('😂', Publication.objects.filter(content__in=[c1, c2]))

        # exclude()
        print('😂', Content.objects.exclude(publications=1))

        # Publication 을 delete() 하면
        print('😂', p1.delete()) # p1 뿐 아니라 p1 을 참조하는 중간테이블 내용도 삭제

        # Publication 을 통해 Content 와의 relation 삭제
        print('😂', p2.content_set.remove(c2)) # -> None

        # relation 을 clear()
        p2.content_set.clear()

        # ----------------------------------------------------------------------
        input('▼▼ ENTER 치면 SQL문 확인...▼▼')