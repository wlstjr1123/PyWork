from django.shortcuts import render, redirect
from django.http import HttpResponse
from board.models import Board
from django.core.paginator import Paginator

# Create your views here.
def board_write(request):
    if request.method == 'GET':
        return render(request, 'board/write.html')
    elif request.method == 'POST':
        user = request.POST.get('user')
        subject = request.POST.get('subject')
        content = request.POST.get('content')

        post = Board(user=user, subject=subject, content=content)
        post.save() # INSERT. post.id/pk

        return render(request, 'board/writeOk.html', {'pk': post.pk})


def board_detail(request, pk):

    try:
        post = Board.objects.get(pk=pk)
        # 조회수 증가
        post.view_cnt += 1
        post.save() # UPDATE
    except Board.DoesNotExist:
        post = None

    return render(request, 'board/detail.html', {'post': post}) # 템플릿에 전달 'post' 라는 이름으로 전달.


def board_list(request):
    posts = Board.objects.all().order_by('-id')

    # 페이징
    # write_pages: 한 [페이징] 당 몇개의 페이지가 표시되나? (기본 10)
    # per_page: 한 '페이지'에 몇개의 글을 리스트 할것인가?
    # page : 현재 몇 페이지?  page= 파라미터로 받기 (기본은 1)
    write_pages = int(request.session.get('write_pages', 10))
    per_page = int(request.session.get('per_page', 10))
    page = int(request.GET.get('page', 1))
    request.session['page'] = page


    paginator = Paginator(posts, per_page)
    page_obj = paginator.get_page(page)

    start_page = ((int)((page_obj.number - 1) / write_pages) * write_pages) + 1
    end_page = start_page + write_pages - 1

    if end_page >= paginator.num_pages:
        end_page = paginator.num_pages

    context = {
        'list': page_obj,
        'write_pages': write_pages,
        
        'start_page': start_page,
        'end_page': end_page,
        'page_range': range(start_page, end_page + 1),
    }

    return render(request, 'board/list.html', context)


def board_update(request, pk):
    if request.method == 'GET':
        try:
            post = Board.objects.get(pk=pk)
        except Board.DoesNotExist:
            post = None
        return render(request, 'board/update.html', {'post': post})
    elif request.method == 'POST':
        subject = request.POST['subject']
        content = request.POST['content']

        post = Board.objects.get(pk=pk) # SELECT
        post.subject = subject
        post.content = content
        post.save() # UPDATE

        return render(request, 'board/updateOk.html', {"pk": post.id})


def board_delete(request):
    if request.method == 'POST':
        id = request.POST['id']

        try:
            post = Board.objects.get(id=id) # SELECT
            deleted_count, deleted_dict = post.delete() # DELETE => Tuple[int, dict[str, int]]
                                            #       (삭제된 객체수, 모델별 삭제수)

            print(f'🐉 삭제:{deleted_count}, {deleted_dict}')
        except Board.DoesNotExist:
            deleted_count = 0

    return render(request, 'board/deleteOk.html', {'result': deleted_count})

# 페이징 예제를 위해 다량의 데이터 준비.
def double_up(request):

    qs = Board.objects.all()

    for post in qs:
        new_post = Board(user=post.user, subject=post.subject, content=post.content)
        new_post.save()

    cnt = Board.objects.count()

    return HttpResponse(f'''
        {cnt}개
    ''')

def board_per_page(request):
    page = request.POST.get('page', 1)
    per_page = request.POST.get('per_page', 10)

    request.session['per_page'] = per_page

    return redirect(f'/board/list/?page={page}')
    
