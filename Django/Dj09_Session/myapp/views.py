from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings

'''
Session

https://docs.djangoproject.com/en/4.0/topics/http/sessions/

★ session 을 사용하려면 migrations 을 해야 한다
> python manage.py makemigrations
> python manage.py migrate

'''
# Create your views here.
def session_list(request):
    context = {
        "title": '세션 목록',
        "summary": 'Session 목록: request.session',

        'session': request.session,
        'cookies': request.COOKIES,
    }

    # request.session 을 통해 세션 접근. SessionStore 객체

    print('😁', request.session)
    print('😁 SESSION_COOKIE_NAME:', settings.SESSION_COOKIE_NAME)

    return render(request, 'session_list.html', context)


import random
def session_create(request):
    context = {
        "title": '세션 생성',
        "summary": 'Session 생성',
    }

    session_name = 'id'
    session_value = random.randint(1, 10)
    context['session_name'] = session_name
    context['session_value'] = session_value

    # 세션 생성
    request.session[session_name] = session_value

    # 세션의 expiry 도 지정 가능
    request.session.set_expiry(30)

    return render(request, 'session_create.html', context)


# 세션 삭제는 del() 로 해당 session 을 삭제 하면 된다.
def session_delete(request):
    context = {
        "title": '세션 삭제',
        "summary": 'Session 삭제',
    }
    session_name = 'id'
    context['session_name'] = session_name
    
    del(request.session[session_name]) # 세션 삭제

    return render(request, 'session_delete.html', context)


def session_invalidate(request):
    context = {
        "title": '세션 invalidate',
        "summary": 'Session invalidate',
    }    
    return


def login(request):
    context = {
        'session': request.session
    }
    return render(request, 'login.html', context)


def loginOk(request):
    admin_id = "admin"
    admin_pw = "1234"


    context = {
    }

    # 로그인 성공 여부 (인증 여부)
    logged_id = request.POST['id'].strip().lower()
    session_name = 'username'
    session_value = logged_id

    if logged_id == admin_id and request.POST['pw'].strip() == admin_pw:
        context['logged'] = True
        
        request.session[session_name] = session_value

        request.session.set_expiry(30)

        return render(request, 'loginOk.html', context)
    else:

        if session_name in request.session:
            del(request.session[session_name]) # 세션 삭제

        return render(request, 'loginOk.html', context)

def logout(request):
    context = {
    }
   
    session_name = 'username'
    if session_name in request.session:
        del(request.session[session_name]) # 세션 삭제
    return render(request, 'logout.html', context)

