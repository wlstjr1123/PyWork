from django.shortcuts import render, redirect
from .models import Post
from .forms import BoardForm
from user.models import User
from django.http import Http404
from tag.models import Tag

# Create your views here.
def board_list(request):
    posts = Post.objects.all().order_by('-id')

    return render(request, 'board_list.html', {'list': posts})

def board_write(request):

    # 현재 로그인 상태인지 부터 확인
    if not request.session.get('user'): # 로그인 상태가 아니면
        return redirect("/user/login/")

    if request.method == 'POST':
        form = BoardForm(request.POST)
        # 검증
        if form.is_valid():
            user_id = request.session.get('user') # 로그인 한 사용자 정보
            user = User.objects.get(pk=user_id)

            post = Post()
            post.title = form.cleaned_data['title']
            post.contents = form.cleaned_data['contents']
            post.writer = user
            post.save()

            # 태그
            tags = form.cleaned_data['tags'].split(',')
            for tag in tags:
                # 이미 DB에 있는 태그이면 읽어와야 함
                # DB에 없는 태그임ㄴ 생성해야 함.
                # 위 두가지 동작이 필요하다.
                # django 에선 이를 한번에 해주는 기능이 있다.

                if not tag: continue

                # name값이 tag 인 Tag객체를
                #  없으면 생성하여 리턴하고 있으면 기존의 것을 읽어온다. -> _tag 에 담김
                #  생성이 되었으면 created 값이 True 다.
                _tag, created = Tag.objects.get_or_create(name=tag)

                post.tags.add(_tag) # 위 _tag 를 post 에 추가

            # 저장후 글 상세보기 로 이동
            return redirect('/board/list/')
    else:
        form = BoardForm()
    form = BoardForm()
    return render(request, 'board_write.html', {'form': form})

def board_detail(request, pk):
    try:
        post = Post.objects.get(pk=pk)
        return render(request, 'board_detail.html', {'post': post})
    except Post.DoesNotExist:
        raise Http404('게시그을 찾을수 없습니다.') # django 에서 기본적으로 제공하는 에러 페이지