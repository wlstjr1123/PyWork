from django.shortcuts import render, redirect, HttpResponse
from .models import User
from django.contrib.auth.hashers import make_password, check_password
from .forms import LoginForm

# Create your views here.
def home(request):
    # user_id = request.session.get('user') # 로그인 상태

    # if user_id:
    #     # 로그인한 user 정보
    #     user = User.objects.get(pk=user_id)
    #     return HttpResponse(f'<h1>로그인 상태: {user.username}</h1>')

    # ㄹ그인 안된 경우 기본화면 출력
    return render(request, 'home.html') # template 에는 reqeust 정보가 자동으로 전달.

def register(request):

    if request.method == 'GET':
        return render(request, 'register.html')
    elif request.method == 'POST':
        username = request.POST['username']   # name='username' 값을 받아온다
        useremail = request.POST['useremail']
        password = request.POST['password']   # name='password' 값을 받아온다
        re_password = request.POST['re-password']   # name='re-password' 값을 받아온다

        res_data = {} # response 에 전달할 데이터 준비

        # 빈 문자, 값이 없으면 검증 에러
        if not (username and useremail and password and re_password):
            res_data['error'] = '모든 값을 입력해야 합니다'
        # password 와 re-password 가 다르면 검증 에러
        elif password != re_password:
            res_data['error'] = '비밀번호가 다릅니다'
        else:
            user = User(
                username=username,
                useremail=useremail,
                password=make_password(password) # 암호화 하여 저장
            )
            user.save()

        return render(request, 'register.html', res_data)

  
# def login(request):
#     if request.method == 'GET':
#         form = LoginForm() # Form 생성하여 템플릿에 전달
#         return render(request, 'login.html', {'form': form})
#     elif request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']

#         res_data = {}

#         if not(username and password):
#             res_data['error'] = 'username, password 를 입력해 주세요'
#         else:
#             try:
#                 user = User.objects.get(username=username)

#                 # 비밀번호 비교
#                 if check_password(password, user.password):
#                     # 로그인 처리 (session 사용)
#                     request.session['user'] = user.id
#                     return redirect('/')
#                 else:
#                     # 비밀번호 불일치
#                     res_data['error'] = '비밀번호를 틀렸습니다.'
#             except:
#                 res_data['error'] = '가입한 회원이 아닙니다'

#         return render(request, 'login.html', res_data)


def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST) # 1 request 받는 값으로 Form 생성.

        # Form 의 데이터 검증
        if form.is_valid(): # is_valid() 는 기본적인 검증. form 오류 발생하면, 관련 '에러정보' 도 form 에 담긴다.
                            #                           그 에러정보가 template 까지 전달되는 것이다.
            # 3. 검증 성공후 처리s
            # session 처리
            request.session['user'] = form.user_id # Form 에 생성된 user_id 값.

            return redirect('/')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})

    
def logout(request):
    if request.session.get('user'):
        # del(request.session.get('user'))
        request.session.pop('user', None) # pop(name, default) 특정 세션 name= 값 삭제하고 리턴. 없으면 디폴트값

    return redirect('/')