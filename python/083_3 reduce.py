print('\n🟦 reduce() 함수 N개 => 1개')
# 구문
# functools.reduce(function, iterable[, initializer])

# function 을 사용해서 iterable을  집계연산을 통해 '하나의 값'을 리턴한다.
# 위 function 은 두개의 매개변수를 받아서 하나의 값을 리턴해야 한다.
# initializer 는 주어지면 첫 번째 인자로서 추가됩니다

# reduce() 의 리턴값 은 value 다.

# 주어진 데이터(들) 의 '합' 을 구하기
dataset = [1, 2, 3, 4]

def total(numbers):
    result = 0
    for number in numbers:
        result += number
        print('result:', result)
    return result

print(total(dataset))

# 위 동작을 reduce 로 간략하게 표현 가능
def add(x, y):
    print(f'😂 {x}, {y}')
    return x + y

from functools import reduce

print(reduce(add, [1, 2, 3, 4, 5]))

# [  1,   2,   3,   4,   5]
#    ↓  ↓
# add(1, 2)
#    ↓
# [   3,      3,   4,   5]
#    ↓      ↓
# add(3,    3)
#    ↓
# [   6,         4,   5]
#    ↓         ↓
# add(6,       4)
#    ↓
# [   10,         5]
#    ↓           ↓
# add(10,         5)
#    ↓
#    15   # 결국 하나의 값으로 reduce 된다


print(reduce(lambda x, y: x + y, [1, 2, 3, 4, 5]))

print('\n😂 initializer (초깃값)')
# [1, 2, 3] ==> [1, 4, 9] < 관점에 따라선 이를 1개짜리 데이터로 볼수 있다 (list 한개)

def func(a, b): # a: list, b: 제곱해서 추가될 값
    print(f'func({a}, {b})')
    a.append(b ** 2)
    return a

print(reduce(func, [1, 2, 3], [])) # 초기값

# lambda 로 가능할까?
# print(reduce(lambda a, b: a.append(b ** 2), [1, 2, 3], []))

print(reduce(lambda a, b: a + [b ** 2], [1, 2, 3], [])) # 가능은 하나, 성능 나쁨

# SCE 활용!
print(reduce(lambda a, b: a.append(b ** 2) or a, [1, 2, 3], []))

# 도전
dataset = [1, 4, 3, 5, 2]
# reduce + lambda 를 사용하여 최댓값을 찾아보세요

print(reduce(
    lambda x, y: x if x > y else y , 
    dataset
    ))


print('\n🟦 각 아이템별 개수 구하기')
dataset = ["dog", "dog", "dog", "cat", "cat", "bird"]
# 개수구하기 결과 =>  {'dog': 3, 'cat': 2, 'bird': 1}
print(reduce(lambda x, y: x.update({y: dataset.count(y)}) or x, dataset, {}))

print(reduce(
    lambda a, b: a.update({b: a.get(b, 0) + 1}) or a,
    dataset,
    {}
))

"""
  {} | ["dog", "dog", "dog", "cat", "cat", "bird"]
     ↘   ↓
    {'dog':1} | ["dog", "dog", "cat", "cat", "bird"]
           ↘   ↓
           {'dog':2} | ["dog", "cat", "cat", "bird"]
                   ↘   ↓
                 {'dog':3} | ["cat", "cat", "bird"]
                        ↘   ↓
                  {'dog':3, 'cat':1} | ["cat", "bird"]
                                    ↘   ↓
                          {'dog':3, 'cat':2} | ["bird"]
                                            ↘   ↓
                               {'dog':3, 'cat':2, 'bird':1}
"""

import os
filepath = os.path.join(r'./data/sample.txt')
with open(filepath, 'r', encoding='utf-8') as fp:
    data = fp.read()

print(data) # 확인

# 알파벳 등장빈도 내림차순으로
"""
[('e', 365), ('t', 297), ('o', 288), ('n', 257), ('a', 245), ('i', 231), ('r', 223), ('s', 201), ('h', 170), 
('d', 129), ('l', 112), ('m', 93), ('u', 91), ('c', 82), ('p', 81), ('f', 61), ('w', 56), ('g', 56), ('y', 50), 
('k', 37), ('b', 32), ('v', 24), ('j', 5), ('q', 2), ('x', 1)]
"""

d = data.lower()
print(
    sorted(
        reduce(
            lambda x, y: y.isalpha() and x.update({y: x.get(y, 0) + 1}) or x,
            d,
            {}
        ).items(),
    key=lambda x: x[1],
    reverse=True
    ), 
)

result = reduce(
    lambda r, e: r.update({e: r.get(e, 0) + 1}) or r,
    filter(str.isalpha, data.lower()),
    {}
)



print('\n', 5, '🟨 프로그램 종료')




























