from django.urls import path
from user import views

urlpatterns = [
    # path(url pattern, view함수)
    path('', views.index),

    # '여러 url'을 -> 하나의 view 함수에 연결
    path('aaa/', views.index),
    path('aaa/bbb/', views.index),
    path('aaa/bbb/ccc/', views.index),

    # 각각 다른 view 함수 연결
    path('user/list/', views.list),
    path('user/detail/4/', views.detail),
    path('user/update/', views.update),
    path('user/delete/', views.delete),
]