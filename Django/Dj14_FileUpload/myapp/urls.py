from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

# app_name 을 설정하면 {% url %} 태그에 app_name 을 사용한 이름으로 설정 가능
#    ex) {% url 'File:upload' %}
app_name = 'File'

urlpatterns = [
    path("", uploadFile, name = "upload"),
    path("download/<int:pk>/", downloadFile, name='download')
]

# MEDIA 경로로도 static 요청이 가능하도록 설정
if settings.DEBUG:
    # 개발환경에서의 MEDIA 경로
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root = settings.MEDIA_ROOT,
    )
else:
    # production 환경에서의 MEDIA 경로.
    ...