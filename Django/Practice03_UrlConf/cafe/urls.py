from django.urls import path
from cafe import views

urlpatterns = [
    path('', views.index),
    path('ranking/', views.ranking),
    path('cafes/area/', views.area),
    path('cafes/theme/', views.theme)
]