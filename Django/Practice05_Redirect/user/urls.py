from django.urls import path
from user import views

urlpatterns = [
    path('login/', views.login),
    path('login/check/', views.login_check),
    path('member/', views.member),
    path('manager/', views.manager),
    path('error/', views.error),
]