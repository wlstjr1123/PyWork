from django.db import models

# Create your models here.
class Document(models.Model):
    # 업로드하는 파일의 title
    title = models.CharField(max_length=200)
    
    # 업로드된 파일
    uploadedFile = models.FileField(upload_to="UploadedFiles/")
    
    # 원본 파일 이름.
    original_name = models.CharField(max_length=200)

    # 업로드된 일시
    datetimeOfUpload = models.DateTimeField(auto_now=True)