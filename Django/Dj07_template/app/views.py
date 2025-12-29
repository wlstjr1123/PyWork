from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from django.template import loader

# MTV 모델에서 Template 의 역할
# Model 은 데이터 표현 담당.
# View 는 Business logic 담당
# Template 는 Presentation logic 담당
# 위 둘은 분리 되어 개발해야 분업및 유지보수 유리

# app 디렉토리 밑에 templates라는 디렉토리를 만듭니다.
# Django는 여기서 템플릿을 찾게 될 것입니다.


# 프로젝트의 TEMPLATES 세팅은  (settings.py)
# Django가 어떻게 템플릿을 불러오고 렌더링 할 것인지 기술합니다.
# 여기에 'APP_DIRS': True 으로 설정된  DjangoTemplates 백엔드를 구성
# DjangoTemplates은 각 INSTALLED_APPS 디렉토리의 《templates》 하위 디렉토리를 탐색합니다.


def func01(request):
    # 템플릿 경로에서 page01.html 을 찾아 Template 객체 리턴.
    template = loader.get_template('page01.html')
    # 템플릿 엔진에서 템플릿을 '처리 process' 한 결과 (rendering 한 결과) 를 response 한다.
    
    
    # return HttpResponse(template.render())

    # 템플릿 엔진에 건내줄 값 (context 값) 과 HttpRequest 객체를 전달해줄수 있다.
    context = {'title': 'ex01', 'summary': '이것이 Template'}
    return HttpResponse(template.render(context, request))

# 위 표현을 쉽게 표현하는 shortcut
# render(requst, 템플릿, context...) 사용
def func02(request):

    return render(request, 'page02.html', {'title': 'ex02', 'summary': '이것이 render() 함수다!'})

# /templates/ 하위 경로를 render() 에 명시 가능
# 템플릿 경로 오류시 TemplateDoesNotExist 발생.
def func03(request):
    context = {}
    context.update({'title': 'ex03'})
    context.update({'summary': 'template 경로 이하 하위 경로'})
    return render(request, 'aaa/bb/page03.html', context)

'''
변수1
템플릿에 context 변수 보내기
   context 란? template 에 전달해줄 dict 형태의 데이터
{{ .. }}  사용
https://docs.djangoproject.com/ko/4.0/topics/templates/#variables

Comments
{# ... #}  single-line comment
{% comment %} ~ {% endcomment %} multi-line comments.

없는 변수의 경우 rendering 되지 않는다 (에러 발생 없다)
'''
def func04(request):
    return render(request, 'page04.html', 
                  {'title': 'Page04: variable', 'summary': '템플릿 변수'})


'''
변수2
템플릿 시스템은 변수의 속성에 접근하기 위해 dot-lookup 문법을 사용

예제의 {{ question.question_text }} 구문을 보면,

Django는
1. Dictionary lookup
   먼저 question 객체에 대해 사전형으로 탐색합니다.
2. Attribute lookup
   탐색에 실패하게 되면 속성값으로 탐색합니다.
3. List-index lookup
   만약 속성 탐색에도 실패한다면 리스트의 인덱스 탐색을 시도하게 됩니다.  
https://docs.djangoproject.com/ko/4.0/intro/tutorial03/#use-the-template-system
'''
def func05(request):
    context = {
        "title" : "변수: Dot-Lookup",
        'summary' : '변수의 속성에 접근하기 위한 방법',


        # Dictionary lookup
        'album' : {
            'song' : '노래노래',
            'artist' : '가수가수',
        },


        # Attribute lookup
        'advisor' : User('김순희', 43),
       
        # List-index lookup
        'points' : [11, 22, 33, 44],


        # 도전
        'members' : [
            User('홍길동', 34),
            User('김만두', 19),
            User('차림표', {
                'main': '짜장면',
                'price': [5600, 7400, 9300]
            })
        ],
    }

    return render(request, 'page05.html', context)

class User:
    def __init__(self, name, info):
        self.name = name
        self.info = info

    def __str__(self): # 텔플릿 엔진에서 객체를 렌더링할때는 __str__() 값으로 렌더링 한다.
        return f'User 의 __str__ 값입니다 {self.name}-{self.info}'


''' -----------------------------------------------------------------------------
필터(Filter)
    필터는 변수와 태그매개변수(tag artument)의 값을 변형한다

    구문 : {{ 변수명|필터 }}
           {{ 변수명|필터:필터매개변수 }}


https://docs.djangoproject.com/en/4.0/topics/templates/#filters

built-in filters: django 에서 기본적으로 제공되는 필터들
   https://docs.djangoproject.com/ko/4.0/ref/templates/builtins/#ref-templates-builtins-filters
custom tags :
   https://docs.djangoproject.com/ko/4.0/howto/custom-template-tags/#howto-writing-custom-template-tags

'''
import datetime
def func06(request):
    context = {
        "title": 'Filter',
        "summary": 'Filter',

        "intnum" : 1000,
        "intnum_str" : "1000",
        "floatnum" : 213.141592,
        "floatnum_str" : "213.141592",
        "f_value1" : 34.23234,
        "f_value2" : 34.00000,
        "f_value3" : 39.56000,

        "word": "django",
        "sentence": 'the web framework for perfectionists with deadlines',
        "now": datetime.datetime.now(),

        "list1" : [
            {'name': 'zed', 'age': 19},
            {'name': 'amy', 'age': 22},
            {'name': 'joe', 'age': 31},
        ],

        "list2" : [
            ('a', 'zoo'),
            ('c', 'cookie'),
            ('b', 'apple'),
        ]        
    }


    return render(request, 'page06.html', context)

''' -----------------------------------------------------------------------------
태그 (Tag)
구문: {% ... %}
태그는 다양한 렌더링 동작을 제공한다.
  ex) contents 삽입
  ex) if, for  와 같은 제어문 구조
  ex) database  객체 접근
  ex) 다른 템플릿 태그에 접근

https://docs.djangoproject.com/ko/4.0/topics/templates/#tags

built-in tags: django 에서 기본적으로 제공되는 태그들
   https://docs.djangoproject.com/ko/4.0/ref/templates/builtins/#ref-templates-builtins-tags
custom tags :
   https://docs.djangoproject.com/ko/4.0/howto/custom-template-tags/#howto-writing-custom-template-tags
'''

# if 태그
# https://docs.djangoproject.com/ko/4.0/ref/templates/builtins/#if
def func07(request):
    context = {
        "title": 'Tag: if',
        "summary": 'if 태그',

        "sentence": "Hello Django Framework!",

        "team_kim": ['김은정', '김선영', '김초희', '김경애', '김영미'],
        "short_track": ['황대헌', '최민정', '이준서'],
    }

    context['fruits'] = ['apple', 'banana', '']
    return render(request, 'page07.html', context)

# for 태그
def func08(request):
    context = {
        "title": 'Tag: for',
        "summary": 'for 태그',

        "team_kim": ['김은정', '김선영', '김초희', '김경애', '김영미'],
        "short_track": ['황대헌', '최민정', '이준서'],

        "points": [(10, -1), (20, -2), (30, -3), (40, -4)],

        "info" : {"매물": '42평 4룸', "보증금": 2000, "세": 140},
    }

    return render(request, 'page08.html', context)


# csrf 태그
# Cross Site Request Forgery 보안위협에 대응하기 위한 태그
# https://docs.djangoproject.com/en/4.0/ref/csrf/
# GET 이외의 방식으로 request 할때는 csrf_token 값이 필요하다.
def func09(request):
    context = {
        "title": 'Tag: csrf',
        "summary": 'csrf 태그 : Cross Site Request Forgery 보안',
    }

    if request.method == "GET":
        return render(request, 'page09.html', context)
    elif request.method == "POST":
        context['submitted_data'] = {
                'email': request.POST['email'],
                'pswd': request.POST['pswd'],
            }
        
        return render(request, 'page09.html', context)

# extends 태그
# https://docs.djangoproject.com/en/4.0/ref/templates/builtins/#extends
#  부모(상위) 템플릿으로부터 상속 받아 템플릿 작성
#  템플릿에서 반복적으로 사용되는 부분을 상위 템플릿으로 작성한뒤
#  이를 extends 하여 다른 템플릿 작성하여 생산성 향상.
#  
# https://docs.djangoproject.com/en/4.0/ref/templates/builtins/#extends
#
#  템플릿 상속 (Template inheritance)
#  https://docs.djangoproject.com/en/4.0/ref/templates/language/#template-inheritance
#
#  extends 태그의 두가지 사용법
#  {% extends "base.html" %}  : 템플릿 파일 명시
#  {% extends variable %}  : 변수에 담긴 문자열이 템플릿 파일명이 된다.
#
#  템플릿 파일명의 경로는 '상대적인 경로' 사용한다
#  가령 아래와 같이 경로 구성되었을 경우
#   dir1/
#       template.html
#       base2.html
#       my/
#           base3.html
#   base1.html
#
#  위의 template.html 에선 아래와 같은 extends 가 유효하다
#     {% extends "./base2.html" %}
#     {% extends "../base1.html" %}
#     {% extends "./my/base3.html" %}
#  
#  부모템플릿에선, 상속 받은 자식템플릿에서 작성할수 있는 블럭을 제공할수 있다.
#  자식템플릿은 해당 이름을 블럭만 작성해서 템플릿을 만들수 있게 된다.
#   {% block 이름 %} ... {% endblock %}
def func10(request):
    context = {
        "title": 'Tag: extends, block',
        "summary": '템플릿 상속',
    }

    return render(request, 'page10.html', context)


# url
# https://docs.djangoproject.com/ko/4.0/intro/tutorial03/#removing-hardcoded-urls-in-templates
# 하드코딩된 접근방식의 문제는 수 많은 템플릿을 가진 프로젝트들의
# URL을 바꾸는 게 어려운 일이 된다는 점입니다.
# 그러나, polls.urls 모듈의 path() 함수에서 인수의 이름을 정의했으므로,
# {% url %} template 태그를 사용하여 url 설정에 정의된 특정한 URL 경로들의 의존성을 제거할 수 있습니다.

# {% url 'pathname' %}
# {% url 'pathname' value %}
def func11(request, id):
    context = {
        "title": 'Tag: url',
        "summary": 'url 태그',
        "id": id,
        "value": [10, 20, 30, 40]
    }
    return render(request, 'page11.html', context)


# {% static '...' %} 사용하면
# settings.py 에 설정한  STATIC_URL을 기준으로 정적 파일 경로를 계산
# 실제 HTML에서는 /static/... 형태의 URL로 변환하여 출력

# 템플릿에서 사용하려면 반드시 템플릿 파일 상단에
# {% load static %} 을 기술해야 한다
def func12(request):
    context = {
        "title": 'load static',
        "summary": 'static url 사용',
    }
    
    return render(request, 'page12.html', context)
