from django import forms
from .models import User
from django.contrib.auth.hashers import check_password

# Form 안에서
#   field 에 대한 정의
#   데이터에 대한 검증코드.

# 이를 통해 View(business logic 처리) 와 폼 검증으 분리하여
# View 단의 코드가 깔끔해진다.

class LoginForm(forms.Form):
    # form 구성하는 필드들
    username = forms.CharField(
        error_messages={
            'required': '사용자 username을 입력해주세요',
        },
        max_length=64, label='사용자 이름')
    password = forms.CharField(
        error_messages={
            'required': '비밀번호를 입력해주세요',
        },
        widget=forms.PasswordInput, label="비밀번호")

    # Form 의 is_valid() 는 기본적인 검증만 수행한다.
    # 우리가 원하는 검증을 하려면 Form.clean() 을 오버라이딩 해야 한다.
    def clean(self):
        print('LoginForm.clean() 호출')
        cleaned_data = super().clean() # 부모쪽의 clean() 먼저 호출. 기본검증 수행. 기본검증 실패하면 valid error 처리함.
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')

        if username and password:
            try:
                user = User.objects.get(username = username)
                if not check_password(password, user.password):
                    self.add_error('password', '비밀번호가 틀렸습니다')
                else:
                    self.user_id = user.id
            except:
                # add_error(field, 에러메세지) <- field 에 에러 추가
                self.add_error('username', '존재하지 않는 username 입니다')