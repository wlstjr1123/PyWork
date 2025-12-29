# 파이썬의 가장 기본적인 출력 함수 print()


# print( 출력내용1, 출력내용2, 출력내용3, ...)
#  위와 같이 print() 함수의 parameter 로 출력할 내용들을 기입하면 된다


# print() 함수는 출력한후 자동적으로 "줄바꿈" 됩니다 (디폴트)

print(100)
print('로켓')
print('모카')
print()
print(10, 20, 30)

# end = 인자
# 출력이 끝난뒤 마지막에 출력하는 문자열
print(10, end='--')
print('hello', end='--')
print(3.14, end='--')

print(100)

# sep = 인자
# separator 출력할 값들 간 구분 문자열
print()
print(10, 20, 30, sep=' ')
print(10, 20, 30, sep='**')
print(12, 32, 57, sep=':')

# 🟦 이스케이프 문자 (escape character)
# '문자열' 내에서 특수한 문자 출력할때 사용
# \와 조합하여 정의됨


# 많이 사용되는 이스케이프 코드
#    \n : 줄바꿈
#    \t : 탭
#    \\ : 역슬래시
#    \' : 홀따옴표
#    \" : 쌍따옴표

print("He says \"I\'m fine\"")
print('He sayes "I\'m fine"')

print("Hello \nPython")
print("He\tllo \tPython")
print("Hee\tllooo \tPython")

# Windows 의 file seprator 는 back slash \ 
# Linux, Mac 의 ...           slach /

path = "C:\Program Files\Microsoft\011_python\times"
print(path)

path = "C:\\Program Files\\Microsoft\\011_python\\times"
print(path)

# Raw String (r-string)
# 문자열 내부의 모~ 든 특수기능 제거한 문자열

path = r"C:\Program Files\Microsoft\011_python\times"
print(path)

# 문자열 포맷팅 (formatting)
print()
print("😊 문자열 포맷팅 (formatting)")

# 방법#1 % 연산자 사용
# 서식지정자(format specifier) 를 포함한 문자열과,
#  각 '서식문자'에 대응하는 데이터들을 연결하여 문자열 완성

# 구문)
#    "서식문자포함문자열" % ( 데이터 튜플 )
a = "Hello %s"
print('a = ', a)

print(a % ("파이썬"))
print(a % ("로켓"))
print(a % ("모카"))

print("내 이름은 %s, 나이는 %d 살" % ("손오공", 20))
print("내 이름은 %s, 나이는 %d 살" % ("모카", 7))

# format specifier (서식 지정자)
#  https://docs.python.org/2/library/string.html


# %d   십진수 정수로 출력
# %f   실수로 출력
# %s   문자열로 출력
# %%   '%' 문자 자체

print("%d %f" % (10, 10))

print("%d %f" % (5.65, 5.65))

import math
PI = math.pi # 원주율
print(PI)

print("%d %f %.1f %.2f %.3f" % (PI, PI, PI, PI, PI))

a, b, c, d, = 10, 100, 1000, 10000
print("%d:%d:%d:%d" % (a, b, c, d))
print("%5d:%5d:%5d:%5d" % (a, b, c, d)) # 5칸 오른쪽 정렬
print("%-5d:%-5d:%-5d:%-5d" % (a, b, c, d)) # 왼쪽 정렬

print("***%f***" % (0.12345))
print("***%4.2f***" % (0.12345)) # 전체적으로 4자리, 소숫점이 2자리
print("***%5.1f***" % (0.12345))

print("***%5.1f%%***" % (0.12345))

# 방법#2 .format() 사용

my_fmt = "My name is {}, I'm {} years old"

print(my_fmt)
print(my_fmt.format('로켓', 1))
print(my_fmt.format('유현석', 39))
print(my_fmt.format(39, "유현석"))

my_fmt = "My name is {name}, I'm {age} years old"
print(my_fmt.format(name="로켓", age=1))
print(my_fmt.format(age=1, name="로켓"))

# name, age = '모카', 7

print("[A{}]".format('Left'))
print("[A{:30}]".format('Left'))
print("[A{:<30}]".format('Left'))
print("[A{:>30}]".format('Rigth'))
print("[A{:^30}]".format('Rigth'))
print("[A{:*^30}]".format('Rigth')) # 패딩문자

print()
print("PI = {}".format(PI))
print("PI = {:.3f}".format(PI))
print("PI = {:+f}".format(PI))

print()
print("{}".format(1234567890))
print("{num:,}".format(num=1234567890))

# 방법#3 f-string 사용

lang = 'Python'
author = 'Guido van Rossum'

print("Language : %s, Author : %s" % (lang, author))
print("Language : {}, Author : {}".format(lang, author))

print(f"Language : {lang}, Author : {author}")

print(f'원주율은 {PI} 입니다')
print(f'원주율은 {PI:.2f} 입니다')

print(f'{1234567890:,}')

# 연습
# [출력결과]
#           Seoul     10,312,545        +91,375
#           Pusan      3,567,910         +5,868
#         Incheon      2,758,296        +64,888
#           Daegu      2,511,676        +17,230
#         Gwangju      1,454,636        +29,774


area, pop, inc = "Seoul", 10312545, 91375
# TODO
print(f'{area:>15}{pop:>15,}{inc:>+15,}')
area, pop, inc = "Pusan", 3567910, 5868
# TODO
print('{:>15}{:>15,}{:>+15,}'.format(area, pop, inc))
area, pop, inc = "Incheon", 2758296, 64888
# TODO
print('%15s%15d%+15d' % (area, pop, inc))
area, pop, inc = "Daegu", "2,511,676", "+17,230"
# TODO
print('%15s%15s%15s' % (area, pop, inc))
area, pop, inc = "Gwangju", "1,454,636", "+29,774"
# TODO
print('%15s%15s%15s' % (area, pop, inc))
