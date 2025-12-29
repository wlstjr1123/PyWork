from django.contrib import admin
from .models import Board

class BoardAdmin(admin.ModelAdmin):
    # board list 에 출력하고픈 필드들으 명시 가능하다.
    list_display = ('id', 'subject', 'user')

# Register your models here.
admin.site.register(Board, BoardAdmin)
