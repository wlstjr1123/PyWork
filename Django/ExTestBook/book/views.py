from django.shortcuts import render, redirect
from book.models import Book

# Create your views here.
def regist(request):
    if request.method == 'GET':
        return render(request, 'book/write.html')
    elif request.method == 'POST':
        title = request.POST.get('title')
        summary = request.POST.get('summary')
        price = request.POST.get('price')

        book = Book(title=title, summary=summary, price=price)
        book.save()

        return redirect(f'/book/detail/{book.id}/')
    
def book_list(request):
    books = Book.objects.all().order_by('-id')

    print(books)

    context = {
        'list': books
    }

    return render(request, 'book/list.html', context)

def detail(request, pk):
    try:
        book = Book.objects.get(pk=pk)
        # 조회수 증가
        book.viewcnt += 1
        book.save() # UPDATE
    except Book.DoesNotExist:
        book = None

    return render(request, 'book/detail.html', {'book': book}) # 템플릿에 전달 'post' 라는 이름으로 전달.

def update(request, pk):
    if request.method == 'GET':
        try:
            book = Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            book = None
        return render(request, 'book/update.html', {'book': book})
    elif request.method == 'POST':
        title = request.POST['title']
        summary = request.POST['summary']
        price = request.POST['price']

        book = Book.objects.get(pk=pk) # SELECT
        book.title = title
        book.summary = summary
        book.price = price
        book.save() # UPDATE

        return redirect(f'/book/detail/{book.id}/')
    
def delete(request):
    if request.method == 'POST':
        id = request.POST['id']

        try:
            post = Book.objects.get(id=id) # SELECT
            deleted_count, deleted_dict = post.delete() # DELETE => Tuple[int, dict[str, int]]
                                            #       (삭제된 객체수, 모델별 삭제수)

            print(f'🐉 삭제:{deleted_count}, {deleted_dict}')
        except Book.DoesNotExist:
            deleted_count = 0

    return redirect(f'/book/list/')