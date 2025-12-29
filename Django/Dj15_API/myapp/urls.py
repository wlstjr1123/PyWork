from django.urls import path
from . import views

urlpatterns = [
    path('test10/', views.test10),
    path('test20/', views.test20),
    path('test30/', views.test30),
    path('test40/', views.test40),
    path('test41/', views.test41),
    path('test50/', views.test50),
]