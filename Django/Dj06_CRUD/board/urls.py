from django.urls import path
from board import views

urlpatterns = [
    path('list/', views.list),
    path('create/', views.create),
    path('read/<id>/', views.read),
    path('update/<id>/', views.update),
    path('delete/', views.delete),
]