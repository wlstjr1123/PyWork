"""
  JSON : JavaScript Object Notation
 	데이터 교환 용도의 JavaScript object 구문
 	오늘날 웹, 앱 등 애플리케이션 개발에서 데이터교환의 중요한 ★텍스트★포맷.


※파이썬과 자바스크립트의 데이터구문은 거의 모양은 동일하나,
명칭이 조금 다른다.

JSON              파이썬  |  자바스크립트
──────────────────────────────────────
숫자           int, float  |    number
문자열            str      |    string
[]               list     |    배열(array)
{name:value..}    dict     |    object
true / false      bool     |    boolean
null              None     |    null


 	JSON 구문에선
 		name/value 쌍에서 name은 반드시 쌍따옴표로 감싸야 한다
 		문자열 데이터도 반드시 쌍따옴표로만 감싸야 한다.
 			ex) {"name":"John"}

        배열이나 object 의 마지막 원소 뒤에 콤마 허용 안함.

 	JSON 으로 담을수 있는 파이썬 data type 들
 		str, int, flost, list, tuple, dict, None

 	JSON 으로 담을수 없는 data type 들
 		set, function, datetime


파이썬에선 JSON 을 다루기 위한 'json' 모듈을 기본 제공한다
"""

import json

print('\n🟦 json.dumps()')
# python 데이터 → JSON 문자열

print(json.dumps(10)) # "10"
print(json.dumps(3.14)) # "3.14"
print(json.dumps("Hello")) # "Hello"xa
print(json.dumps('철수', ensure_ascii=False)) # "Hello"
# ensure_ascii = False <- 한글이 인코디 ㅇ안되어 저장되게 하기

print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))
print(json.dumps([10, 20, 30]))
print(json.dumps(('a', 'b', 'c')))
print(json.dumps({'name': 'John', 'age': 14}))

# print(json.dumps(lambda x: x)) # 함수는 json 변환 안된다!

j1 = {
    "name": "James", 
    'birth':'0525',   # JSON 텍스트에선 " ~ " 로 바뀐다
    "age": 30, 
    'height': 164.3, 
    'address': None,   # None 은 null  로 바뀐
    'married': False,
    'scores': [10, 20, 30, ],  # list, tuple 는 array 로.   마지막 콤마는 제거됨.
    'colors': ('black', 'white',),
    'family': {
        'spouser': "Kelly",
        'children': ['Tom', 'Jerry'],
    },    
}

print(json.dumps(j1))
print('*' * 20)
print(json.dumps(j1, indent=2))


print('\n🟦 json.loads()')
# json 문자열 → 파이썬 데이터


json_texts = [
    "[4, 5, 6]", # 배열
    '{"name": "hong"}', # object
    # "{'name': 'hong'}", # JSON 의 문자열 key 는 반드시 "~" 로 묶여야 한다.
    "null",
]
for text in json_texts:
    obj = json.loads(text)
    print(obj, type(obj))
    




print('\n🟦 json.dump(obj, file)')
# 파이썬 데이터 -> JSON 파일

import os
jsonfile = os.path.join('out', 'jsondata.json')

data = {
    "name": "권지연",
    "birth": "2025-09-15",
    "age": 10,
}

with open(jsonfile, "w") as f:
    json.dump(data, f)




print('\n🟦 json.load(file)')
# JSON 파일 -> 파이썬 데이터

with open(jsonfile, "r") as f:
    data = json.load(f)
    
print(data, type(data))




