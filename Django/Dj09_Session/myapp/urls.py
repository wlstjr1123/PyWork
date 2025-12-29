from django.urls import path, include
from myapp import views

urlpatterns = [
    path('session_list/', views.session_list),
    path('session_create/', views.session_create),
    path('session_delete/', views.session_delete),
    path('session_invalidate/', views.session_invalidate),


    path('login/', views.login),
    path('loginOk/', views.loginOk),
    path('logout/', views.logout),
]