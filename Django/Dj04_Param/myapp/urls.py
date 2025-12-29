from django.urls import path, register_converter
from myapp import views

# custom path converter 사용
class FourDigitYearConverter:
    regex = '[0-9]{4}' # 정규표현식을 제공해주어야 한다 (필수)

    def to_python(self, value):
        # value 를 python 데이터로 변환
        return int(value)

    def to_url(self, value):
        # value 를 url 에서 사용할 str로 변환
        # 32 -> 0032
        # return '%04d' % value
        return str(value.zfill(4))
    
register_converter(FourDigitYearConverter, 'yyyy')

urlpatterns = [
    # GET + query string
    path('page1/', views.page1), # GET + query string
    path('page2/', views.page2), # 동일한 anme이 여러개
    path('page3/', views.page3), # escape()
    path('page4/', views.page4), # form + GET 사용 # page5/ 로 submit
    path('page5/', views.page5),
    path('page6/', views.page6), # form + POST 사용
    path('page7/', views.page7),
    path('page8/', views.page8),

    # URL 에 값을 담아 보내기

    # ※ EndPoint : 
    path('article1/<year>/', views.article1),

    # 다음과 같이 value 에 path converter 를 명시 가능.
    path('article2/<int:year>/', views.article2),
    path('article3/<int:year>/<int:month>/', views.article3),

    # 기본적으로 제공되는 path converter
    # str: non-empty 문자열, '/' 는 제외, (디폴트)
    # int: 0 혹은 양의 정수값. int값으로 리턴
    # slug: ASCII 문자, 숫자, - , _ , str값으로 리턴  ex) building-your-1st-django-site
    # uuid: UUID 객체로 리턴, 문자열소문자, '-'  ex)  075194d3-6885-417e-a8a8-6c931e272f00
    # path : '/' 도 포함한 문자열, URL 의 일부분 표현
    path('article4/<int:year>/<int:month>/<str:subject>/', views.article4),

    # custom path variable 사용
    path('article5/<yyyy:year>/', views.article5),

    # 하나의 path 에 여러 변수를 담을수 있다.
    path('article6/<int:year>-<int:month>-<int:day>/', views.article6),
]