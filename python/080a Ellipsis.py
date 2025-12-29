# Ellipsis 객체 (내장 상수)
# ...는 Ellipsis 객체를 나타내며, 이는 다음과 같이 확인할 수 있다

print(...) # Ellipsis
print(type(...))

print('\n😊 1. 슬라이싱에 사용된다.')
#   - list 의 slicing 에 사용할수는 없다.
#   - Numpy 등.. 에서 다차원 배열을 슬라이싱할때 자주 사용
import numpy as np

# 3 x 4 x 2
my_list = [
    [
        [1, 2],[3, 4],[5, 6],[7, 8],
    ],
    [
        [9, 10],[11, 12],[13, 14],[15, 16],
    ],
    [
        [17, 18],[19, 20],[21, 22],[23, 24],
    ],
]

# print(my_list)

import pprint # pretty print
# pprint.pprint(my_list)

arr = np.arange(24).reshape(3, 4, 2)
# print(arr)

# print(arr[:, :, 1])
print(arr[..., 1])  # 위와 동일하게 동작


print('\n😊 2. 미완성 블럭에 사용')

def my_func():
    ...

if True:
    ...

while False:
    ...


print('\n😊 3. 사용자 정의 의미 부여')
# 개발자가 Ellipsis를 특별한 의미의 파라미터나 키로 사용하는 경우

def my_func(x):
    if x is Ellipsis:
        return 'special'
    return 'normal'

print(my_func(...))

# ex) FastAPI 등에서 File(...), Body(...), Query(...), Path(...)

print('\n😊 4. 함수의 default parameter 값으로도 활용')

def my_func(value=...):
    if value is ...:
        raise NotImplementedError('value는 꼭 필요합니다')
    return value * 2

print(my_func(21))
print(my_func())