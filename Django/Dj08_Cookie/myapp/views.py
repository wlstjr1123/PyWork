from django.shortcuts import render

# Create your views here.
def cookie_list(request):
    context = {
        'title': '쿠키목록',
        'summary': 'Cookie 목록: reqeust.COOKIES',
        'cookies': request.COOKIES
    }
    #request.COOKIES <- dict 형태(name-value)

    return render(request, 'cookie_list.html', context)

import random
def cookie_create(request):
    context = {
        'title': '쿠키 생성',
        'summary': 'Cookie 생성'
    }

    cookie_name = 'id'
    cookie_value = random.randint(1, 10)
    context['cookie_name'] = cookie_name
    context['cookie_value'] = cookie_value

    # Cookie 는 response 에 담아 보내야 한다.
    # render() 의 리턴값은 responsem 객체 (HttpResponse)
    response = render(request, 'cookie_create.html', context)
    response.set_cookie(key=cookie_name, value=cookie_value, expires=30)
    return response

def cookie_delete(request):
    context = {
        'title': '쿠키 삭제',
        'summary': 'Cookie 삭제'
    }

    cookie_name = 'id'
    context['cookie_name'] = cookie_name

    response = render(request, 'cookie_delete.html', context)
    response.set_cookie(key=cookie_name, expires=0)
    return response

def login(request):

    context = {
        'cookies': request.COOKIES,
    }
    return render(request, 'login.html', context)

def loginOk(request):
    admin_id = "admin"
    admin_pw = "1234"


    context = {
    }

    # 로그인 성공 여부 (인증 여부)
    logged_id = request.POST['id'].strip().lower()
    cookie_name = 'username'
    cookie_value = logged_id

    if logged_id == admin_id and request.POST['pw'].strip() == admin_pw:
        context['logged'] = True
        response = render(request, 'loginOk.html', context)

        # 쿠키생성
        response.set_cookie(cookie_name, cookie_value, expires=30)
        return response
    else:
        # 실패하면 쿠키 생성 안하고, 혹시 남았더라도 삭제
        response = render(request, 'loginOk.html', context)
        response.set_cookie(cookie_name, expires=0)
        return response

def logout(request):
    context = {
    }

    cookie_name = 'username'
    response = render(request, 'logout.html', context)
    response.set_cookie(cookie_name, expires=0)
    return response
