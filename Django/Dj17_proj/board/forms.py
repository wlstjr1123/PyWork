from django import forms

# 게시판에 입력받을 내용은 '제목' 과 '내용'뿐이다.
# 작성자는 '현재 로그인 한 사용자' 다.
class BoardForm(forms.Form):
    # 제목
    title = forms.CharField(
        error_messages={
            'required': '제목을 입력해주세요',
        },
        max_length=128, label='제목')

    # 내용
    contents = forms.CharField(
        error_messages={
            'required' : '내용을 입력해주세요',
        },
       widget=forms.Textarea, label='내용') # <textarea> 로 생성
    
    # 태그
    tags = forms.CharField(
        required=False, label='태그'
    )