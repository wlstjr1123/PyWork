from django.urls import path, register_converter
from book import views

urlpatterns = [
    path('find/', views.find),
    path('regist/', views.regist),
    path('<id>/', views.detail),
]