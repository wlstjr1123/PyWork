from django.db import models

# Create your models here.
class Post(models.Model):
    # 제목
    title = models.CharField(max_length=128, verbose_name="제목") 
    # 내용
    contents = models.TextField(verbose_name="내용") # TextField 는 길이 제한 없음
    # 작성자
    # User:Post = 1:N
    writer = models.ForeignKey('user.User', on_delete=models.CASCADE, verbose_name='작성자')

    # Post:Tag = N:M
    tags = models.ManyToManyField('tag.Tag', verbose_name='태그')

    # 등록시간
    registered_dttm = models.DateTimeField(auto_now_add=True, verbose_name='등록시간')

    class Meta:
        db_table = 't_post'
        verbose_name = '게시글'
        verbose_name_plural = '게시글(들)'

    def __str__(self):
        return f'[{self.title} by {self.writer.username}]'