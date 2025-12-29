from django.shortcuts import render, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import random

# Create your views here.
@csrf_exempt
def index(request): # view 함수는 호출될때 Request 객체를 받는다.
    print('😁 user.views.index() 호출됨')

    info = request_info(request)

    value = random.randint(1, 10)

    # view 함수는 HttpResponse를 리턴해야 한다. 리턴하는게 곧 response 된다.
    return HttpResponse(f"""
                        Hello Django
                        <p>request info: {info}</p>
                        <hr>
                        <p>{value}</p>
                        """)

@csrf_exempt
def list(request):
    print('user/views.list() 호출됨')
    info = request_info(request)

    return HttpResponse(f"""
        <h3>List<h3>
        <p>request info : {info}</p>
    """)    

@csrf_exempt
def detail(request):
    print('user/views.detail() 호출됨')
    info = request_info(request)

    return HttpResponse(f"""
        <h3>Detail<h3>
        <p>request info : {info}</p>
    """)    

@csrf_exempt
def update(request):
    print('user/views.update() 호출됨')
    info = request_info(request)

    return HttpResponse(f"""
        <h3>Update<h3>
        <p>request info : {info}</p>
    """)

@csrf_exempt
def delete(request):
    print('user/views.delete() 호출됨')
    info = request_info(request)

    return HttpResponse(f"""
        <h3>Delete<h3>
        <p>request info : {info}</p>
    """)

# HttpRequest 객체 정보
def request_info(request):
    path = request.path
    scheme = request.scheme
    method = request.method

    result = '\n'
    result += f'path: {path}' + '\n'
    result += f'method: {method}' + '\n'
    result += f'scheme: {scheme}' + '\n'


    print('🟨request info :', result)

    return result.replace('\n', '<br>')
