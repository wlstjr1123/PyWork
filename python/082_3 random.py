# 🟦 파이썬의 표준 라이브러리
# Python Standard Library


# 파이썬 설치시 '기본적'으로 설치된 라이브러리로부터 사용 가능한 함수들


# 라이브러리(library) 란 파이썬 프로그래밍에 사용가능한 프로그램을을 모아놓은 것.


# https://docs.python.org/3/library/index.html    <-- Python Standard Library


# import 하여 사용 가능


print('\n😊 random 모듈')
import random

# for _ in range(10):
#     print(random.random()) # 0.0 <= 1.0 [0.0, 1.0) 사이의 난수값 리턴

# random.seed(임의의 숫자K)  <-  랜덤 결과값 고정
random.seed(42)
for _ in range(10):
    print(random.random())

random.seed(None)
print('-' * 10)
for _ in range(10):
    print(random.randint(1, 10)) # [1, 10] 사이 정수 난수값

data = ['모카', '두부', '누렁이', '야옹이']
random.shuffle(data)

# Quiz
# shuffle 사용해서 로또번호 추출   1 ~ 45 숫자중 랜덤 6개


# [출력예시]
# [7, 12, 41, 43, 38, 19]
data = list(range(1, 46))
random.shuffle(data)
random.choices()
print(data)



print('\n' * 5, '🟨 프로그램 종료')