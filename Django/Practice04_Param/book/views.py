from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.html import escape

# Create your views here.
def find(request):

    genre = request.GET.get('genre', '')
    price = request.GET.get('price', '')

    return HttpResponse(f"""
        책검색<br>
        장르:{genre}<br>
        가격:{price}<br>
    """)

def detail(request, id):
    return HttpResponse(f"""
        {id}번 책 상세정보
    """)

@csrf_exempt
def regist(request):

    if request.method == 'GET':
        return HttpResponse(f"""
            <form action="/regist/" method="POST">
                책이름 : <input type="text" name="name"> <br>
                저자 : <input type="text" name="author"> <br>
                <input type="submit" value="제출">
            </form>
        """)
    elif request.method == 'POST':
        return HttpResponse(f"""
            책이름 {request.POST['name']}
            저자 {request.POST['author']}
        """)