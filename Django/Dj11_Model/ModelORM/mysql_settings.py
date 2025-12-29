'''
장고 프로젝트 안에 데이터베이스 세팅을 둘 파일을 생성
이 안의 정보는 공개되어서는 안되는 DB 접속 정보이므로
Github 등에 올릴때에는 때는 이 파일을 .gitignore에 넣어야한다.

'''

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'db2508', # 사용할 database 이름
        'USER': 'user2508', # 계정명
        'PASSWORD': '1234', # 비밀번호
        'HOST': 'localhost', # DB 호스트
        'PORT': '3306'
    }
}