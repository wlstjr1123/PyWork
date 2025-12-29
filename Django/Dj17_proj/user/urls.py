from django.urls import path
from . import views

app_name = 'User'

# user.urls.py
urlpatterns = [
    path('register/', views.register, name='register'), # 회원가입
    path('login/', views.login, name='login'), # 로그인 (인증)
    path('logout/', views.logout, name='logout'), # 로그아웃 진행
]