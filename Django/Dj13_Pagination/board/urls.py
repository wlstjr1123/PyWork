from django.urls import path
from board import views

urlpatterns = [
    path('write/', views.board_write, name="board_write"), # /board/write/
    path('detail/<int:pk>/', views.board_detail, name='board_detail'), # /board/detail/<id>/
    path('list/', views.board_list, name='board_list'), # /board/list/
    path('update/<int:pk>/', views.board_update, name='board_update'), # /board/update/<id>/
    path('delete/', views.board_delete, name='board_delete'), # /board/delete/
    
    path('double_up/', views.double_up),

    path('per_page/', views.board_per_page),
]