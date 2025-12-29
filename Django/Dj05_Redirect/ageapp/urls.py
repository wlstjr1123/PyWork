from django.urls import path
from ageapp import views

urlpatterns = [
    path('age_input/', views.age_input),
    path('age_check/', views.age_check),
    path('adult/', views.adult),
    path('underage/', views.underage),

    # 일반적으로
    # 작성/삭제/수정 등의 동작완료후 redirect하여
    # 동작 완료 결과를 보여주는데 활용
    path('list/', views.list),
    path('create/', views.create),
]