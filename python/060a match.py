print("\n🟦 match ~ case 문")
# 파이썬 3.10 부터 도입
# C, Java 등의 switch-case 문과 비슷하지만 더 강력
# 공식명칭: 구조적 패턴 매칭 (Structural Pattern Matching)
#        https://peps.python.org/pep-0636/
#        https://docs.python.org/3/whatsnew/3.10.html#pep-634-structural-pattern-matching

# match-case 는 if-elif-else 를 대체하는 더 직관적인 문법
# 구조 패턴 매칭 가능 → 튜플, 리스트, 클래스, 딕셔너리 등 복잡한 데이터에도 적용
# |, _, if 등을 이용해 다양한 조건 표현 가능

# match <값> 형태로 시작
# 내부에는 case 블록이 여러 개.
# 위에서부터 차례대로 패턴이 매칭되면 해당 블록이 실행.

""" 구문
match subject:
    case <pattern_1>:
        <action_1>
    case <pattern_2>:
        <action_2>
    case <pattern_3>:
        <action_3>
    case _:
        <action_wildcard>
"""

n = 4

match n:
    case 1:
        print('월요일')
    case 2:
        print('화요일')
    case 3:
        print('수요일')
    case _: # _ 는 무엇이든 매칭
        print('기타요일')

print('\n😊 여러값 매칭')

command = 'stop'

match command:
    case 'start' | 'run': # | 연산자로 여러 패턴을 묶을수 있다. OR연결
        print('시작합니다')
    case 'stop' | 'end':
        print('종료')
    case _:
        print('알 수 없는 명령')


print('\n😊 구조적 매칭')
# tuple, list 등의 데이터의 구조에 따라 분기할 수 있다.

point = (-6, 4)

match point:
    case (0, 0):
        print('원점')
    case (0, y): # (0, ?) # 두번째 ? 값이 y 에 대입되어 해당 블럭 실행
        print(f'y축 위 (y={y})')
    case (x, 0):
        print(f'x축 위 (x={x})')
    case (x, y):
        print(f'좌표: ({x}, {y})')

data = [10, 20, 30, 40, 50, 60]

match data:

    case [10, 20, 30, 40]:
        print(f'정확히 {data}')
    case [10, x]: # 정확히 원소 2개 list . 첫번째 원소 10
        print(f'2개의 원소 x={x}')
    case [10, x, *rest]: # rest 는 나머지 요소를 list 로 packing 해 온다.
        print(f'10으로 시작하는 리스트. x={x}, rest={rest}')
    case _:
        print('다른 리스트')


# 중첩 구조 매칭
data = ('user', ('Alice', 25))

match data:
    case ('user', (name, age)):
        print(f'사용자 이름: {name}, 나이: {age}')

# dict 매칭
data = {'id': 1, 'name': 'Alice'}
data = {'id': 100, 'name': 'Alice'}

match data:
    case {'id': 1, 'name': name}:
        print(f'id {1}:{name} 유저 발견')
    case {'id': user_id, 'name': _}:
        print(f'id={user_id} 인 다른 유저')

print('\n가드 guard')
# 조건부 매칭. if 조건문을 case 와 함께 사용 가능.

data = 15

match data:
    case n if n % 2 == 0:
        print('짝수')
    case n if n % 2 == 1:
        print('홀수')

point = (3, 4)

match point:
    case (x, y) if x == y:
        print(f'대각선 위의 점')
    case (x, y) if x > y:
        print('x가 더 큼')
    case (x, y) if x < y:
        print('y 가 더 큼')



print('\n' * 1, '🟨 프로그램 종료')







