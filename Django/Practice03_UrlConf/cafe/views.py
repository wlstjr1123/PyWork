from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    return HttpResponse('cafe 홈')

def ranking(request):
    return HttpResponse('카페 랭킹')

def area(request):
    return HttpResponse('지역별 카페모음')

def theme(request):
    return HttpResponse('테마별 카페모음')
