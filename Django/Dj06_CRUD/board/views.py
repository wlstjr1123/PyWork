from django.shortcuts import HttpResponse, redirect
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
nextId = 4 # 다음에 생성될 게시글 데이터의 id
topics = [
    {'id':1, 'title':'routing', 'body':'Routing is ..'},
    {'id':2, 'title':'view', 'body':'View is ..'},
    {'id':3, 'title':'Model', 'body':'Model is ..'},
]

def HTMLTemplate(articleTag, id=None):
    global topics

    contextUI = ''
    if id != None:
        contextUI = f"""
            <form action="/board/delete/" method="post" style="display:inline">
                <input type="hidden" name="id" value={id}>
                <button>delete</button>
            </form>
            <form action="/board/update/{id}/" method="get" style="display:inline">
                <button>update</button>
            </form>


        """

    ol = ''
    for topic in topics:
        ol += f'<li><a href="/board/read/{topic["id"]}/">{topic["title"]}</a></li>'

    return f'''
        <html>
            <body>
                <h1>CRUD</h1>
                <ul>
                    {ol}
                </ul>
                {articleTag}
                <hr>
                <div>
                    <button onclick="location.href = '/board/create/'">create</button>
                    {contextUI}
                </div>
            </body>
        </html>
    '''

def list(request):
    article = '''
        <h2>목록</h2>
        Hello, Django
    '''
    return HttpResponse(HTMLTemplate(article))

def read(request, id):
    global topics
    article = f'<h1>읽기(read): {id}/h1>'
    for topic in topics:
        if topic['id'] == int(id):
            article += f'<h3>제목: {topic["title"]}</h3>내용: {topic["body"]}'

    return HttpResponse(HTMLTemplate(article, id))

@csrf_exempt
def create(request):
    global nextId

    if request.method == 'GET':
        article = '<h1>생성(Create)</h1>'
        article += '''
            <form action="/board/create/" method="POST">
                <p>제목: <input type="text" name="title" placeholder="title"></p>
                <p>본문: <textarea name="body" placeholder="body"></textarea></p>
                <p><input type="submit"></p>
            </form>
        '''
        return HttpResponse(HTMLTemplate(article))
    elif request.method == 'POST':
        title = request.POST['title']
        body = request.POST['body']
        newTopic = {'id': nextId, 'title': title, 'body': body} # 새로운 글
        topics.append(newTopic)

        url = f'/board/read/{nextId}/' # 이후 작성된 글의 상세 보기 url 로.

        nextId = nextId + 1
        return redirect(url)

@csrf_exempt
def update(request, id):
    global topics

    if request.method == 'GET':
        for topic in topics:
            if topic['id'] == int(id):
                selectedTopic = topic
                break
        
        if selectedTopic:
            article = f'<h1>수정(Update): {id}</h1>'
            article += f'''
                <form action="/board/update/{id}/" method="POST">
                    <p>제목: <input type="text" name="title" placeholder="title" value="{selectedTopic['title']}"></p>
                    <p>본문: <textarea name="body" placeholder="body">{selectedTopic['body']}</textarea></p>
                    <p><input type="submit"></p>
                </form>
            '''
            return HttpResponse(HTMLTemplate(article, id))
    
    elif request.method == "POST":
        title = request.POST['title']
        body = request.POST['body']

        for topic in topics:
            if topic['id'] == int(id):
                topic['title'] = title
                topic['body'] = body
                break
        
        return redirect(f'/board/read/{id}/') # 수정 직후에는 수정한 글에대한 상세보기로 redirect

@csrf_exempt
def delete(request):
    global topics

    if request.method == 'POST':
        id = request.POST['id']
        for i, topic in enumerate(topics):
            if topic['id'] == int(id):
                topics.pop(i) # list 에서 i번째 삭제하여 리턴.
                return redirect('/board/list/') # 삭제 성공후 list로 redirect
            
    # 삭제 실패하면 다시 상세보기로 이동
    return redirect(f'/board/read/{id}/')