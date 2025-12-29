from django.shortcuts import render, HttpResponse
import inspect

# Create your views here.
def webtoon(request):
    return HttpResponse(f"""
                        <h3>{request.path}</h3>
                        <p>{inspect.currentframe().f_code.co_name}</p>
                        """)

def weekday(request):
    return HttpResponse(f"""
                        <h3>{request.path}</h3>
                        <p>{inspect.currentframe().f_code.co_name}</p>
                        """)

def genre(request):
    return HttpResponse(f"""
                        <h3>{request.path}</h3>
                        <p>{inspect.currentframe().f_code.co_name}</p>
                        """)

def artlist(request):
    return HttpResponse(f"""
                        <h3>{request.path}</h3>
                        <p>{inspect.currentframe().f_code.co_name}</p>
                        """)
