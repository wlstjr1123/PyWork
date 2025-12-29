# 정규표현식 regular expression

# 문자열 검색, 치환  등의 동작에 있어서
# 단순한 '문자열 비교' 를 하는 것이 아니라
# 특정 '패턴'과 비교하고자 할때 이를 단 몇줄의 코드로 구현 가능!
# 주어진 문자열에서 패턴을 찾아내는 것을 '패턴 매칭(pattern matching)' 이라 함

# 사용자가 입력한 문자열 패턴 유효성 체크 등에 많이 사용
#  		ex) 주민등록번호, URL, email, 비밀번호,
#  			날짜포맷(yyyy-mm-dd)
#  			전화번호(010-xxxx-xxxx) ...

# 장점: 코딩량 저감, 거의 대부분의 언어에서 공용으로 사용.
# 단점: 처음에 배우기 어렵고, 코드 가독성 떨어뜨림.

# 정규표현식 연습 사이트 추천
# : https://regexr.com/    (정규식 , 문자열 매칭 연습)
# : https://regexone.com/  ( step by step 으로 연습 하기 좋음)
# : https://regexper.com/  (특징: 시각화, 정규식을 이미지로 다운가능)

# 파이썬의 정규표현식 기본 모듈 re
# 정규표현식 패턴문자열 -> re.compile -> Pattern 객체 생성
# Pattern 객체의 메소드를 사용하여 패턴 매칭 (검색, 치환) --> Match 객체 결과

#  정규표현식 설명
#  ^ 문자열 시작
#  $ 문자열 종료
#  . 임의의 문자 [단 ‘'는 넣을 수 없습니다.]
#  * 앞 문자가 0개 이상의 개수가 존재할 수 있습니다.
#  + 앞 문자가 1개 이상의 개수가 존재할 수 있습니다.
#  ? 앞 문자가 없거나 하나 있을 수 있습니다.
#  [] 문자의 집합이나 범위를 표현합니다. -기호를 통해 범위를 나타낼 수 있습니다. ^가 존재하면 not을 나타냅니다.
#  {} 횟수 또는 범위를 나타냅니다.
#  () 괄호안의 문자를 하나의 문자로 인식합니다. (그룹)
#  | 패턴을 OR 연산을 수행할 때 사용합니다.
#  \s 공백 문자
#  \S 공백 문자가 아닌 나머지 문자
#  \w 알파벳이나 숫자
#  \W 알파벳이나 숫자를 제외한 문자
#  \d [0-9] 숫자
#  \D 숫자를 제외한 모든 문자

import re

regex = 'My....' # My 로 시작하고 임의의 문자 4개에 매칭

# "My1234", "My abc", "My%$#@" <- 전체 매칭.
# "my1234", "My123", "asdfMyasd" <- 매칭 없음
# "aaaaMybbbb" <- 부분 매칭.
# "MyAlbum MyGoods My Birthday" <- 매칭은 여러개 발생 가능

pat = re.compile(regex) # pattern 객체 생성
print(pat, type(pat))

input_str = "-My1234-" # 입력 문자열 준비

print('🟦\nPattern객체의 메소드들')
# Pattern객체를 사용하여 문자열 검색 가능

# match()  문자열의 처음부터 정규식과 매치되는지 조사한다.
# search()  문자열 전체를 검색하여 정규식과 매치되는지 조사한다.
# findall()  정규식과 매치되는 모든 문자열(substring)을 리스트로 리턴한다
# finditer()  정규식과 매치되는 모든 Match 결과들을 iterator 객체로 리턴한다
# sub()  정규식과 매칭되는 문자열 치환

match = pat.search(input_str) # 패턴매칭을 수행하여 입력문자열 검색 -> Math 객체 리턴

print(match)

match = pat.search('hello') # 매칭되는게 없으면 None 리턴
print(match)

# 매칭된 문자열(들)을 담아서 list 로 리턴
result = pat.findall('MyAlbum MyGoods My Birthday')
print(result)

# 매칭된 Match 객체(들)을 담아서 iterable 로 리턴
result = pat.finditer('MyAlbum MyGoods My Birthday')
print(result)

for match in result:
    print(match)

# 새로운 Pattern 정의
p = re.compile('[a-z]+') #소문자들로만 이루어진 패턴

m = p.match('python') # Match 객체 리턴
print(m)

# match() 는 문자열 '처음'부터 매칭 시키기 때문에 매칭이 안됨.
# 매칭이 없으면 None 리턴
m = p.match('2025 python') # Match 객체 리턴
print(m)

print('\n😊 Match 객체의 메소드들')
# 어떤 문자열이 매치되었는가?
# 매치된 문자열의 인덱스는 어디서부터 어디까지인가?

# group()	매치된 문자열을 리턴한다.
# start()	매치된 문자열의 시작 위치를 리턴한다.
# end()	매치된 문자열의 끝 위치를 리턴한다.
# span()	매치된 문자열의 (시작, 끝) 에 해당되는 튜플을 리턴한다.

# search() 는 첫번쨰 매칭만 리턴
m = p.search('2025 python festival')
print(m)

print(m.group())
print(m.start())
print(m.end())
print(m.span())

print('\n😊 group')
# 정규표현식 패턴 안에서 ( ) (괄호) 로 묶으면 '그룹' 이 된다
p = re.compile('(My)(....)')

m = p.match("My1234")
print(m)

print(m.groups()) #('My', '1234')
print(len(m.groups())) # 그룹의 개수

# 매개변수가 없으면, 매칭된 전체 문자열을 한꺼번에 반환
print(m.group(), m.start(), m.end(), m.span())

# 매개변수가 group=0 이면 없는것과 동일 (디폴트)
print(m.group(0), m.start(0), m.end(0), m.span(0))

# 매개변수가 1 부터 그룹
# 첫번째 그룹이 1번 그룹이다
print(m.group(1), m.start(1), m.end(1), m.span(1))
print(m.group(2), m.start(2), m.end(2), m.span(2))

print("\n🟦 re 의 함수")
# re.match(), re.search(), re.findall(), re.finditer()
# re.compile + match() 의 축약형

m = re.match('My....', 'My1234')
print(m)

print(re.findall('[a-z]+', 'life is too short'))
print(list(re.finditer('[a-z]+', 'life is too short')))

print('\n😊 정규표현식 과 r-string')

# r 문자는 raw string으로 백슬래시 문자를 escaping하지 않고 남겨두기 때문에 정규표현식과 같은 곳에 유용하다. 
p = re.compile('\\d')
p = re.compile(r'\d')

print('\n😊 정규표현식을 활용한 치환')
#  re.compile() + sub()
#  re.sub()

a = "123456-1234567"

print(re.sub(r'\d', '*', a))
print(re.sub(r'\D', '*', a))

data = """
park 800905-1049118
kim  700905-1059119
"""

p = re.compile(r'(\d{6})[-](\d{7})')
print(p.sub(r'\g<1>-*******', data))

# \g<1> : 1번 group


print('\n' * 5, '🟨 프로그램 종료')

















