# 🟦 파이썬 기본입력 함수 input()
# 기본적으로 input() 함수는 키보드로 부터 입력받아
# 문자열(str) 으로 리턴합니다

"""
a = input()
print('a =', a, type(a))
"""

# print(a + 10)

""" 
a = int(input())
print('a =', a, type(a))
print(a + 10) 
"""

# 프롬프트를 사용한 input 입력
""" 
height = float(input("키를 입력하세요 cm:"))
print(f"입력한 height={height / 100:.1f}m") 
"""

# 연습: 단위변환
# 1야드(yd)는 91.44cm이고 1인치(in)는 2.54cm이다.
# 처음에는 야드를 입력받고, 두번째는 인치를 입력받아 
# 각각 cm로 변환하여 다음 형식에 맞추어 소수 둘째자리까지 출력하시오.​


# [실행예]
# yard 입력: 23.45
# inch 입력: 41.273
# 23.45 yard 는 2144.27cm
# 41.27 inch 는 104.83cm
""" 
yard = float(input("yard 입력: "))
inch = float(input("inch 입력: "))
print(f'{yard} yard 는 {(yard * 91.44):.2f}cm')
print(f'{inch} inch 는 {(inch * 2.54):.2f}cm') 
"""

# a, b, c = input("3개 입력하세요")

# 😊 여러값 입력받기
# 방법1: input().split()
""" 
a, b, c = input("3개 입력하세요").split()
print(f'a={a}, b={b}, c={c}')

# input() => "10 30 50" => split() => "10", "20", "30"

print(a + b + c) 
"""

# 방법2: 입력한 str(들) 을 한번에 변환하기 => map() 함수 사용
""" 
a, b, c = map(int, input("3개 입력하세요").split())
print(f'a={a}, b={b}, c={c}')
print(a + b + c) 
"""

#  input() =>  "10 20 30"
#  split() => "10" ,"20", "30"
#  map()  =>   ↓     ↓    ↓
#            int()  int()  int()
#              ↓     ↓     ↓ 
#              10    20     30

# [연습]
# 세 개의 정수를 입력받아 합과 평균을 출력하는 프로그램을 작성하시오.
# (단 평균은 소수 이하를 버림하여 정수 부분만 출력한다.)


# [입력예]
# 3개의 정수 입력:10 20 44
# 합= 74
# 평균= 24
a, b, c = map(int,input("3개의 정수 입력:").split())
print(f'합= {a + b + c}')
print(f'평균= {int((a + b + c) / 3)}')


print('\n' * 5, '🟦 프로그램 종료')