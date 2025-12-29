from django.urls import path
from book import views

urlpatterns = [
    path('regist/', views.regist, name="book_regist"),
    path('list/', views.book_list, name="book_list"),
    path('detail/<int:pk>/', views.detail, name="book_detail"),
    path('update/<int:pk>/', views.update, name="book_update"),
    path('delete/', views.delete, name="book_delete")
]