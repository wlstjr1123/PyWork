from django.db import models

# Create your models here.
class Board(models.Model):
    user = models.CharField(max_length=20, verbose_name='작성자') # 작성자
    subject = models.CharField(max_length=200, verbose_name='제목') # 제목
    content = models.CharField(null=True, blank=True, verbose_name='내용') # 내용    blank=True : 폼에서 빈 입력 허용.
    view_cnt = models.IntegerField(default=0, verbose_name='조회수') # 조회수
    reg_date = models.DateTimeField(auto_now_add=True, verbose_name='작성일') # 생성일자

    class Meta:
        db_table = 't_post' # 물리적으로 생성되는 테이블명.
        verbose_name = '게시글' # 모델 이름
        verbose_name_plural = '게시글(들)' # 모델 이름 (복수형)

    def __str__(self):
        return f'🟪Board [id={self.id}, user={self.user}, subject={self.subject}, content={self.content}, reg_date={self.reg_date}]'