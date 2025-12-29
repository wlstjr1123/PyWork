print('😊 math 모듈')

import math

print(math.pi)
print(math.e) # 자연로그

print(math.radians(180)) # 180도 (degree) -> radian

# 삼각함수 cos(), sin(), tan()...
print(math.cos(math.radians(60)))
print(math.tan(math.radians(90)))

# 제곱근
print(math.sqrt(4))

# math 모듈
#   ceil(n) 주어진 숫자보다 큰 정수중에 가장 작은 정수
#   floor(n) 주어진 숫자보다 작은 정수중에 가장 큰 정수
#   trunc(n) 소숫점 이하 제거


# round(n) : 기본 내장함수
data = [1.2, 1.7, -1.2, -1.7]

for d in data:
    print(d, '|', math.ceil(d), math.floor(d), math.trunc(d), round(d))


print('\n😊 sys 모듈')
import sys

print(sys.version) # 파이썬 버전
 
print('\n'.join(sys.path)) # 모듈검색 경로

print(sys.getrecursionlimit()) # 재귀 깊이 제한 조회
sys.setrecursionlimit(2000)
print(sys.getrecursionlimit())

print(sys.maxsize) # 표현가능한 정수 최대값

print(sys.getdefaultencoding())

# sys.exit()


print('\n' * 5, '🟨 프로그램 종료')