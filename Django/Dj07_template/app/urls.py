from django.urls import path
from app import views

urlpatterns = [
    path('ex01/', views.func01), # loader + render
    path('ex02/', views.func02), # render()
    path('ex03/', views.func03), # 하위경로
    path('ex04/', views.func04), # 변수, comment
    path('ex05/', views.func05), # dot-lookup
    path('ex06/', views.func06), # filter
    path('ex07/', views.func07, name='if'),  # tag if
    path('ex08/', views.func08, name='for'),  # tag for
    path('ex09/', views.func09, name='csrf'),  # tag csrf
    path('ex10/', views.func10, name='extends'),  # tag extends
    path('ex11/<int:id>/', views.func11, name='urltag'),  # tag url
    path('ex12/', views.func12, name='load_static'), # load static
]