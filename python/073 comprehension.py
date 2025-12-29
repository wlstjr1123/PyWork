# 🟦 Comprehension 구문
# List Comprehension  -->  list 안에 포함된 for문  --> list 생성
# Dict Comprehension  -->  dict 안에 포함된 for문 --> dict 생성
# Set Comprehension -->  set 안에 포함된 for문 --> set 생성
# Generator Expression (GE) (v for ...)  (해당단원에서 다룸)

# 주어진 리스트의 원소 데이터 들을 * 3 하여 새로운 리스트 작성하기
# ex) [1, 2, 3, 4] ==> [3, 6, 9, 12]

# 일단 지금까지 배운 방법으로 한다면

a = [1, 2, 3, 4]
result = []
for num in a:
    result.append(num * 3)


print("\n🟦 List Comprehension")
# List Comprehension 구문
# [표현식 for 항목 in 반복가능객체 (if 조건)]

result = [num * 3 for num in a]
print(result)

result = ['라온' for num in a]
print(result)

result = [num * 3 for num in range(10)]
print(result)

#  짝수에만 3을 곱하여 담고 싶다면 다음과 같이 "if 조건"을 사용할 수 있다
# [1, 2, 3, 4] --> [6, 12]

a = [1, 2, 3, 4]
result = [
    num * 3 
    for num in a 
    if num % 2 == 0]
print(result)

print()

# 아래와 같이 짝수에만 적용되게 하려면? 홀수는 그대로.
# [1, 2, 3, 4]
#  ↓  ↓  ↓  ↓
# [1, 6, 3, 12]   <- 2, 4 에만 x3 적용

a = [1, 2, 3, 4]
result = [
    num * 3 if num % 2 == 0 else num
    for num in a
]
print(result)

# for문 2개 이상 사용도 가능

# [표현식 for 항목1 in 반복가능객체1 if 조건1
#         for 항목2 in 반복가능객체2 if 조건2
#         ...
#         for 항목n in 반복가능객체n if 조건n]

print(
    [
        f'{i}-{j}' 
        for i in range(10) if i % 2 == 0
            for j in range(10, 13)
    ]
)

# 구구단의 모든 결과를 담는 리스트
"""
['2 x 1 = 2',
 '2 x 2 = 4',
 ...
 '9 x 7 = 63',
 '9 x 8 = 72',
 '9 x 9 = 81']

"""
print('\n구구단')
result = [
    f'{i} x {j} = {i * j}'
    for i in range(2, 10)
        for j in range(1, 10)
]

for i in result:
    print(i)

print()
print()

# 주어진 dataset 에서 제곱의 결과가 10보다 큰 결과만 담은 list 작성
# [1, -2, 3, -4, 5]
#  ↓ ↓
# [16, 25]
dataset = [1, -2, 3, -4, 5]
print(
    [
        i ** 2
        for i in dataset
        if i ** 2 > 10
    ]
)

print("\n🟦 Set Comprehension")
# Set Comprehension 구문
# {표현식 for 항목 in 반복가능객체 (if 조건)}

print(
    [
        num % 3
        for num in range(10)
    ]
)

print(
    {
        num % 3
        for num in range(10)
    }
)

print("\n🟦 Dict Comprehension")
# Dict Comprehension 구문

print(
    {
        num:num**2
        for num in range(5)
    }
)

pets = {
    '모카': '강아지',
    '로켓': '강아지',
    '라온': '고양이',
    '먼지': '고양이'
}

print({
    k: v
    for k, v in pets.items()
    if v != '고양이'
})

print({
    k: v
    for k, v in pets.items()
    if k != '모카'
})


# -------------------------------------------------------
print('\n😊 Generator Expression')
(
    ch
    for ch in 'hello'
) # 결과는 generator 객체. 이 또한 iterable 하다

print(list((
    ch
    for ch in 'hello'
)))

for i in (ch for ch in 'hello'):
    print(i)

print('-'.join(ch for ch in 'hello'))

print('\n' * 5, '🟨 프로그램 종료')