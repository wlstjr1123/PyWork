from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def login(request):
    return HttpResponse(f"""
        <form action="/login/check/" method="POST">
            아이디: <input type="text" name="id"/><br/>
            패스워드: <input type="password" name="pwd"/> <br/>
            <input type="submit" value = "전송"/>
        </form>
    """)

ids = [
    {'id': 'user1', 'pwd':'1111', 'is_admin': False},
    {'id': 'admin2', 'pwd':'2222', 'is_admin': True}
]

@csrf_exempt
def login_check(request):

    id = request.POST['id']
    pwd = request.POST['pwd']

    for data in ids:
        if id == data['id'] and pwd == data['pwd']:
            if data['is_admin']:
                return redirect('/manager/')
            else:
                return redirect('/member/')
            
    return redirect('/error/')
        
def member(reqeust):
    return HttpResponse('회원페이지입니다.')

def manager(reqeust):
    return HttpResponse('관리자페이지입니다.')

def error(reqeust):
    return HttpResponse('없는 계정입니다.')