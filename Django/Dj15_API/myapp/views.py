from django.shortcuts import render, HttpResponse

# Create your views here.
from dotenv import load_dotenv
load_dotenv() # 기본적으로 .env 파일을 환경변수로 읽어옴.
                # 성공하면 True 리턴

import os
key = os.getenv('korean_stddic_key')

def test10(request):

    return HttpResponse("<h1>Test10</h1>")
            # 기본 text/html 은 text/html

def test20(request):
    return HttpResponse("<h1>Test20</h1>", content_type="text/plain")

def test30(request):
    response = HttpResponse('{"Title":"test30"}', content_type="application/json", status=201)
    response['x-key'] = 'abcedf'
    response['x-secret'] = '12345667'
    return response

def test40(request):
    return render(request, 'test40.html')

def test41(request):
    return render(request, 'test41.html')

import requests
from django.http import JsonResponse
def test50(request):
    q = request.GET['q']
    req_type = 'json'
    url = f'https://stdict.korean.go.kr/api/search.do?key={key}&q={q}&req_type={req_type}'

    response = requests.get(url)
    res_data = response.json()

    return JsonResponse(res_data)
