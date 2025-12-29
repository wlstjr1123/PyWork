from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.html import escape
from urllib.parse import urlencode, parse_qs

# view 함수의 첫번째 매개변수는  HttpRequest 객체다
# client 로부터 넘어오는 parameter 들이 담겨져 있다
# https://docs.djangoproject.com/en/4.0/ref/request-response/#httprequest-objects

# 브라우저에서 직접 get 방식으로 받아올수 있다.
# request.GET  : dict 형태로 parameter 들의 name: value 받아옴
#   (QueryDict 타입객체다)
# 받아온 parameter 들은 무조건 문자열(str) 이다
# 숫자타입에 대한 산술,비교연산 하려면 반드시 형변환 하자.

# Create your views here.
def page1(request):

    # name = request.GET['name']
    # age = request.GET['age']
    # 위의 경우 name, age 값이 없으면 keyError

    name = request.GET.get('name', '두부')
    age = request.GET.get('age', 4)

    print('😁 page():', request.GET)

    return HttpResponse(f"""
        <h2>Page1 : GET + query string</h2>
        name: {name}, {escape(type(name))}<br>
        age: {age}, {escape(type(age))}<br>
        성인여부: {int(age) > 19}<br>
    """)

# 동일한 name 의 값이 여러개 전달되면?
# http://127.0.0.1:8000/page2/?name=aaa&name=bbb&age=20
# getlist() 메소드 사용
def page2(request):
    # 위의 page1/ 의 경우에는마지막 name 값이 추출된다
    print('😁 page2():', request.GET)

    names = request.GET.getlist('name') # name= 의 value 들의 list 리턴.
    age = request.GET['age']

    return HttpResponse(f"""
        <h2>Page 2 : 동일한 name 이 여러개</h2>    
        name : {','.join(names)}<br>
        age : {age}<br>
    """)

def page3(request):

    name1 = 'alpha'
    age1 = 20

    name2 = 'James Bond'
    age2 = 42

    name3 = '<hello>'
    age3 = 53

    return HttpResponse(f"""
        <h2>Page 3 : GET 방식 link 만들기</h2>    
        <a href='/page1/?name={name1}&age={age1}'>클릭1</a><br>
        <a href='/page1/?name={urlencode(parse_qs(name2))}&age={age2}'>클릭2</a><br>
        <a href='/page1/?name={name3}&age={age3}'>클릭3</a><br>
    """)

form_elements = """
    <input type="hidden" name="data1" value="alpha">
    <input type="hidden" name="data2" value="beta">
    Name: <input type="text" name="name" size="15"><br>
    ID: <input type="text" name="id" size="15"><br>
    PassWord: <input type="password" name="pw" size="15"><br>
    취미 : <input type="checkbox" name="hobby" value="sports">
    스포츠 <input type="checkbox" name="hobby" value="tour">
    여행 <input type="checkbox" name="hobby" value="movie">
    영화감상 <input type="checkbox" name="hobby" value="hiking">등산<br>
    성별 :<input type="radio" name="gender" value="man">
    남성 <input type="radio" name="gender" value="woman">여성<br>
    <select name="local">
        <option value="seoul">서울</option>
        <option value="kwang">광주</option>
        <option value="busan">부산</option>
        <option value="kang">강릉</option>
    </select><br><br>
    <br>
    메모: <textarea rows="5" cols="10" name="memo"></textarea>
   
    <br>
    <input type="submit" value="전송">
    <input type="reset" value="초기화">
"""
# form + GET사용
def page4(request):
    return HttpResponse(f"""
        <h2>Page 4 : form + GET</h2>    
        <form action="/page5">
           {form_elements}
        </form>
    """)

def page5(request):
    print(f'page5(): {request.GET}')
    # 기본적으로 객체의 __str__ 이 렌더링 된다.
    return HttpResponse(f"""
        {escape(request.GET)}
    """)

# form + POST
def page6(request):
    return HttpResponse(f"""
        <h2>Page 6 : form + POST</h2>    
        <form action="/page7/" method="POST">
           {form_elements}
        </form>
    """)

@csrf_exempt # GET 이외의 방식으로 요청시 CSRF 처리를 해야만 한다.
def page7(request):
    print(f'page7(): {request.POST}')


    return HttpResponse(f"""
        {escape(request.POST)}    
    """)

# 동일한 url 로
# GET 방식일때는 form 양식 페이지 보여주기
# POST 방식으로는 form submit 처리
# request.method 값으로 분기
@csrf_exempt
def page8(request):

    if request.method == 'GET':
        print('page8() GET:')
        return HttpResponse(f"""
            <h2>Page 8 : form</h2>    
            <form action="/." method="POST">
                {form_elements}
            </form>
        """)
    elif request.method == 'POST':
        print('page8() POST:', request.POST)
        return HttpResponse(f'''
            data1: {request.POST.get('data1', '')}<br>
            data2: {request.POST.get('data2', '')}<br>
            name: {request.POST['name']}<br>
        ''')

# year 값이 없으면 에러다.  <- 'article1/<year>/'
# year 가 아닌 다른 변수명으로 해도 에러다
# URL에 담긴값 받을때도 기본적으로 str값이다
# 산술연산및 비교연산을 위해서는 반드시 형변환해야한다
def article1(request, year):

    print(f"""
        article1():
          path: {request.path}
          year: {year} {type(year)}
    """)

    return HttpResponse(f"""
        <h2>article1 : {year}</h2>
        2000년 이후: {int(year) - 2000}년 경과 <br>
        {year}년도 기사목록
    """)

def article2(request, year):

    print(f"""
        article2():
          path: {request.path}
          year: {year} {type(year)}
    """)

    return HttpResponse(f"""
        <h2>article2 : {year}</h2>
        2000년 이후: {year - 2000}년 경과 <br>
        {year}년도 기사목록
    """)

def article3(request, **kwargs):

    year = kwargs['year']
    month = kwargs['month']

    print(f"""
        article3():
          path: {request.path}
          year: {year} {type(year)}
          month: {month} {type(month)}
    """)

    return HttpResponse(f"""
        <h2>article3 : {year}</h2>
        2000년 이후: {year - 2000}년 경과 <br>
        {year}년도 {month}월 기사목록
    """)

# def article4(request, year, month, subject):
def article4(request, month, year, subject): # 순서 바뀌어도 ok
    # http://127.0.0.1:8000/article4/2021/4/corona/  (OK)
    # http://127.0.0.1:8000/article4/2021/4/코로나/  (에러)
    #     (↑ slug는 ASCII 문자, 숫자정도만 가능, slug 가 아닌 str 이었으면 가능.)

    print(f"""
        article4():
          path: {request.path}
          year: {year} {type(year)}
          month: {month} {type(month)}
          subject: {subject} {type(subject)}
    """)

    return HttpResponse(f"""
        <h2>article4 : {year}</h2>
        2000년 이후: {year - 2000}년 경과 <br>
        {year}년도 {month}월 {subject} 관련 기사목록
    """)

def article5(request, year):
    print(f"""
        article5():
          path: {request.path}
          year: {year} {type(year)}
    """)

    return HttpResponse(f"""
        <h2>article5 : {year}</h2>
        2000년 이후: {year - 2000}년 경과 <br>
        {year}년도 기사목록
    """)

def article6(request, year, month, day):
    
    print('article 6:')
    print('path:', request.path)
    print('year:', year, type(year))
    print('month:', month, type(month))
    print('day:', month, type(day))
    
    return HttpResponse(f'''
        <h2>article 6 : {year}</h2>  
        2000년 이후: {year > 2000} <br>
        {year}년 {month}월 {day}일 의 기사목록
    ''')



