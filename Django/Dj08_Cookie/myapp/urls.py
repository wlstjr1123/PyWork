from django.urls import path
from myapp import views

urlpatterns = [
    path('cookie_list/', views.cookie_list),
    path('cookie_create/', views.cookie_create),
    path('cookie_delete/', views.cookie_delete),

    path('login/', views.login),
    path('loginOk/', views.loginOk),
    path('logout/', views.logout),
]