from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=20)
    summary = models.CharField()
    price = models.IntegerField(default=0)
    viewcnt = models.IntegerField(default=0)
    regdate = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'exan_book' # 물리적으로 생성되는 테이블명.

    def __str__(self):
        return f'🟪Book[id={self.id}, title={self.title}, summary={self.summary}, price={self.price}, viewcnt={self.viewcnt}, regdate={self.regdate}]'