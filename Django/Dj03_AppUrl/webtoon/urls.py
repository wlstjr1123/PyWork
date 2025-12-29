from django.urls import path
from webtoon import views

urlpatterns = [
    path('', views.webtoon), # webtoon/
    path('weekday/', views.weekday), # webtoon/weekday/
    path('genre/', views.genre), # webtoon/genre/
    path('artlist/', views.artlist), # webtoon/artlist/
]