# 위의 double(), add() 와 같이 단독으로 사용 가능한 함수들도 있고
# 특정 객체에서만 동작하는 함수들도 있다.  (이러한 함수를 메소드(method) 라고도 한다)

# 이러한 메소드 사용(호출) 하는 구문은
#   객체.함수(인자..)

# 객체(object)와 메소드(method)를 정의하고 사용하는 것은 class 단원에서 다룹니다

# 파이썬의 모든 데이터는 객체(object) 입니다
# int, float, str, list, dict, tuple, set 등은 모두 객체(object) 입니다
# 따라서 각 객체들은 (거의) 함수들을 갖고 있습니다.

# 문자열 함수들
# 대표적으로 문자열(str)은 많은 함수(메소드)들을 갖고 있습니다.
# str 의 대표적인 함수들  ==>  split, join, replace, format

# https://docs.python.org/3/library/stdtypes.html#textseq   

# 참고로
# https://docs.python.org/3/
# https://docs.python.org/2/
    
# 에서 찾고자 하는 함수의 기능에 대한 메뉴얼 확인 가능
# 좌상단 언어에서 korean 선택하면 한글번역 본도 제공됨 (일부만)

# 대부분의 문자열 메소드는 chaining 된다.
# 문자열ㅇㄴ immutable(불변). 문자열의 어떤한 메소드도 문자열 변경 안합니다.

data = [
    '\n😊 upper(), lower()',
    # upper() : 문자열을 전부 대문자로 만드는 함수 
    # lower() : 문자열을 전부 소문자로 만드는 함수 

    str1 := "Apple",
    str1.upper(),
    str1.lower(),
    str1, # 원본 변경 안함.

    'Car' == 'car', # 대문자와 소문자는 다르다
    'Car'.upper() == 'car'.upper(),

    # 실제 이는 아래와 같이 동작한다
    # 'car'.upper() => str.upper('car')
    #  적용되는 메소드(함수) 이름은 str.upper 다
    #  이를 map,filter,reduce 등에서 적용 가능하다
    str.upper('car'),
    ('car'.upper(), str.upper('car')),

    list(map(str.upper, ['moka', 'raon'])),

    '\n😊 strip()',
    # 문자열의 좌우 공백 제거
    a := '     Hello, World!    ',
    f'[{a}]',
    f'[{a.strip()}]'
    f'[{a.strip().upper()}]'

    '\n😊 replace()',
    # replace(a, b)  문자열 치환
    # 주어진 문자열에서 a 를 찾아 b 로 치환
    a := 'Hello, World!',
    a.replace('H', 'J'),

    a := "    21,300원    ",
    # 도전
    # "  21,300원 "  --> 정수 21300 으로 바꾸기
    int(a.strip().replace(',', '').replace('원', '')),
    int(a.strip().replace(',', '')[:-1]),

    '\n😊 split(), join()',
    animals := ['야옹이', '먼지', '누렁이', '두부'],
    '-'.join(animals),

    data := '사과,바나나,파인애플,포도,복숭아',
    data.split(','),

    '강아지 고양이 종달새'.split(), # 매개변수 없으면 공백기준으로 쪼갬.
    '강아지 고양이 종달새'.split(' '), # 이렇게 공백기준 쪼개는건 비추.
    '     강아지     고양이     종달새   '.split(' '),
    '     강아지     고양이     종달새   '.split(),
    data := "데이터 분석을 위한 파이썬 프로그래밍",
    # "파이썬" 을 => "Python" 으로 바꾸려면?
    data.replace('파이썬', 'Python'),

    # 위 동작을 join, split 으로 만들수 있다?
    'Python'.join(data.split("파이썬")),


    '\n😊 index(), find()',
    # 주어진 문자열을 '찾으면' 원본문자열 내의 index 리턴 (0 이상의 값)
    # 못찾으면 
    #   index() 는 ValueError
    #   find() 는 -1 리턴

    a := "hello python",
    a.index('lo'),
    a.find('lo'),

    # a.index('/'), # ValueError: substring not found
    a.find('x'), # 못 찾으면 -1 리턴

    '\n😊 count()',
    # 문자열 내에서 특정 문자열 패턴의 반복 횟수
    a := 'aaabbbabababbababbbaaabaaba',
    a.count('a'),
    a.count('ba'),

    [10, 10, 10, 20, 30, 40].count(10),

    "\n🟦isdigit(), isnumeric(), isdecimal()",
    a := '12345678',
    (a.isdigit(), a.isnumeric(), a.isdecimal()),

    a := '3²',
    (a.isdigit(), a.isnumeric(), a.isdecimal()),
    # 3²에서 ²는 특수문자이지만 isdigit() 함수와 isnumeric() 함수로는 True가 반환
    # isdigit() 함수는 단일 글자가 '숫자' 모양으로 생겼으면 무조건 True를 반환하는 함수. 
    #    즉, 숫자처럼 생긴 '모든 글자'를 숫자로 친다.
    # 그에 비해 isdecimal() 함수는 주어진 문자열이 int형으로 변환이 가능한지 알아내는 함수이기 때문에 
    #    특수문자 중 숫자모양을 숫자로 치지않는다.
    # isnumeric() 함수는 숫자값 표현에 해당하는 문자열까지 인정한다. 
    #    제곱근 및 분수, 거듭제곱 특수문자도 isnumeric() 함수는 True를 반환하는 것을 알 수 있다.

    a := '⅔',
    (a.isdigit(), a.isnumeric(), a.isdecimal()),
    a := '3.14',
    (a.isdigit(), a.isnumeric(), a.isdecimal()),
    
    '\n🟦 startswith(), endswith()',
    # 문자열이 특정 문자열로 시작/종료 하는지 여부
    a := "https://www.nytimes.com/2000/01/01/news/visions-identity-a-generation-s-anthem-smells-like-teen-pressure.html",
    a.startswith('http'),
    a.startswith('ttp'),
    a.endswith('.html'),

    '\n🟦 패딩 zfill(), rjust(), ljust()',
    '1'.zfill(4),
    '2'.zfill(4),
    '34'.zfill(4),
    '555'.zfill(4),

    '1'.rjust(5, '*'),
    '12'.rjust(5, '*'),
    '123'.rjust(5, '*'),
    '1234'.rjust(5, '*'),
    
    '1'.ljust(5, '*'),
    '12'.ljust(5, '*'),
    '123'.ljust(5, '*'),
    '1234'.ljust(5, '*'),

    '\n🟦 ord() chr()',
    # ord() : 문자의 코드값
    # chr() : 코드의 문자값

    (ord('a'), ord('A')),
    (chr(97), chr(65)),

    f'알파벳 개수 {ord('z') - ord('a') + 1}',
    f'한글 개수 {ord('힣') - ord('가') + 1}',

    data := [
        "aAaA",   # 1
        "aaAA",   # 2
        "AAaa",   # 3
        "AaAa"    # 4 
    ],
    sorted(data),

    '\n😊 str과 비교연산자',
    "a" < "b",
    'abc' > 'abd',
    'AaAa' < 'aAaA',
    '가마귀' > '까마귀',


]

for d in data: print(d)


print('\n😊 계수하기 (갯수 세기)')
# 등장하는 알파벳의 개수 -> dict 결과 만들기
# Dict Comprehension 사용 
# 대소문자 구분 하지 않기, 1개 이상 등장하는 알파벳만
# hint : 알파벳 리스트 , lower, upper, count 

word = "Alice in wonderland"

# {'a': 2,
#  'c': 1,
#  'd': 2,
#  'e': 2,
#  'i': 2,
#  'l': 2,
#  'n': 3,
#  'o': 1,
#  'r': 1,
#  'w': 1}

print(word)

# 방법1 dict 활용
result = {}

for ch in word.lower():
    if ch.isalpha():
        if not result.get(ch): # 첫 등장이면
            result[ch] = 1
        else: # 이미 이전에 한번이라도 등장했다면
            result[ch] += 1
    print(f'{ch} -> {result}')

print(result)

print('-' * 20)

# 방법2 : get() + default값 활용
result = {}

for ch in word.lower():
    if 'a' <= ch <= 'z':
        result[ch] = result.get(ch, 0) + 1

print(result)

# 방법3 : comprehension + count()
print({
    ch: word.lower().count(ch)
    for ch in word.lower()
    if ch.isalpha()
})


