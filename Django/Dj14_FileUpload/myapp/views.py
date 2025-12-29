from django.shortcuts import render
from .models import *

import os
import mimetypes
from django.conf import settings
from django.http import FileResponse
from django.core.files.storage import FileSystemStorage
from urllib.parse import quote # url encoding

# Create your views here.
def uploadFile(request):
    
    if request.method == 'POST':
        fileTitle = request.POST['fileTitle']

        # 파일 업로드가 발생하면 물리적으로 전송된 파일데이터는 request.FILES 에 저장된다.
        # dict 형태로 저장되며, 각각의 파일을 UploadFile (혹은 그 상속 객체) 다.  https://docs.djangoproject.com/en/4.0/ref/files/uploads/

        uploadedFile = request.FILES['uploadedFile'] # name="uploadedFile" -> UploadedFile 객체

        print('👌 업로드 파일 정보')
        print('\tuploadedFile =', type(uploadedFile))
        print('\tname =', uploadedFile.name) # 업로드한 파일의 original name
        print('\tsize =', uploadedFile.size) # 업로드한 파일의 용량 byte
        print('\tcontent_type =', uploadedFile.content_type) # 업로드한 파일의 content type (MIME type)

        # 업로드한 파일 정보를 DB에 저장
        document = Document(
            title = fileTitle,
            uploadedFile = uploadedFile,
            original_name  = uploadedFile.name,
        )
        document.save() # INSERT ★실제로 이 시점에서 파일의 물리적인 저장 발생. 중복된 이름의 파일이라면 rename되어 저장.
        # 일단 저장하게 되면 FileField.name 에는 rename 된 이름이 담긴다.

        print('\t저장후 name=', document.uploadedFile.name)
        print('\t저장후 name=', document.uploadedFile.url)

    # DB에 저장된 목록 보여주기
    documents = Document.objects.all().order_by('-pk')

    return render(request, "upload-file.html", {'files': documents})

# 파일 다운로드
# FileResponse 객체 생성 : 다운로드 전송할 파일 지정
# 'Content-Disposition' 헤더값 설정 : 다운받을 파일명 지정
def downloadFile(request, pk):

    d = Document.objects.get(pk=pk)

    original_name = d.original_name # 업로드 당시 원본 파일명

    root_path = os.path.join(settings.MEDIA_ROOT) # MEDIRA root 경로
    file_name = d.uploadedFile.name # 물리적으로 저장되어 있는 파일 경로
    full_path = os.path.join(root_path, file_name) # 다운로드할 파일의 전체 경로

    # 파일의 mimetype 추출
    mimetype = mimetypes.guess_type(full_path)[0] # (maintype, subtype) tuple 형태. ex) ('image/png', None)
    # 확인 안되는 mimetype 인 경우, 기본적으로 'application/octet-stream' 으로 세팅.
    if not mimetype: mimetype = 'application/octet-stream'

    file_size = os.path.getsize(full_path)

    print(f'✨[파일 다운로드]\n\t{full_path} :{file_size} bytes ({mimetype})\n\t ↓\n\t{original_name}')

    fs = FileSystemStorage(root_path)
    response = FileResponse(fs.open(file_name, 'rb'), content_type=mimetype)
    # response header 설정
    # Content-Disposition 헤더 설정하여 '원본' 이름으로 다운로드 하게 함
    response['Content-Disposition'] = f'attachment; filename="{quote(original_name)}"' # 어떠한 이름으로 다운로드 받을지 설정. filename= 은 url encoding 꼭!
    response['Content-Length'] = file_size

    return response