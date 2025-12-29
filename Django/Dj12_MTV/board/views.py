from django.shortcuts import render
from board.models import Board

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


    return render(request, 'board/list.html', {'list': posts})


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