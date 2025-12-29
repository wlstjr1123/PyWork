from django.contrib import admin
from .models import Post
# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'registered_dttm')

admin.site.register(Post, PostAdmin)