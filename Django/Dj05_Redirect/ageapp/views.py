from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt

def age_input(request):
    return HttpResponse(f'''
        <form action="/age_check/" method="POST">
            당신의 나이를 입력하세요<br/>
            <input type="text" name="age" size=4/><br/>
            <input type="submit" value = "전송"/>
        </form>
    ''')



def age_check(request):
    age = int(request.GET['age'])
    if age > 19:
        return redirect(f'/adult/?age={age}')
    else:
        return redirect(f'/underage/?age={age}')

def adult(request):
    age = int(request.GET['age'])
    return HttpResponse(f'''
        <h2>성인입니다</h2>
        당신은 {age}세 입니다.
        당신은 성인 입니다... 사이트를 이용하실 수 있습니다..<br>
        <a href="/age_input/">처음으로</a>
    ''')





def underage(request):
    age = int(request.GET['age'])
    return HttpResponse(f'''
        <h2>미성년자입니다</h2>
        당신은 {age}세 입니다.
        당신은 미성년자 입니다....사이트 이용이 불가능합니다...<br>
        {19 - age}년 뒤에 사용 가능합니다 <br>
        <a href="/age_input/"> 처음으로</a>
    ''')


cd_list = [
    {'title': 'Take On Me', 'artist': 'A-ha'},
    {'title': 'Take Down Me', 'artist': 'B-ha'},
]

def list(request):
    global cd_list

    contents = ''
    for cd in cd_list:
        contents += f'<li>TITLE: {cd['title']}, ARTIST: {cd['artist']}</li>'

    return HttpResponse(f'''
        <ol>
            {contents}
        </ol>
        <button onclick="location.href='/create/'">추가하기</button>
    ''')

@csrf_exempt
def create(request):
    global cd_list

    if request.method == 'GET':
        return HttpResponse(f'''
            <form action="/create/" method="POST">
                TITLE: <input type="text" name="title"><br>
                ARTIST: <input type="text" name="artist"><br>
                <input type="submit">
                <button type="button" onclick="location.href='/list/'">목록으로</button>
            </form>
        ''')
    elif request.method == 'POST':
        cd_list.append({
            'title': request.POST['title'],
            'artist': request.POST['artist'],
        })
        return redirect('/list/')

