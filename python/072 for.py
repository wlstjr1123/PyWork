# 🟦 for 순환문
# 기존의 다른 프로그래밍 언어의 for 문에 비해 파이썬은 매우 직관적이고 사용하기 편리

# 구문]
# for 변수 in iterable객체:
#     수행할 문장1
#     수행할 문장2
#     ....
# else:
#      순환문 빠져나오기 전에 수행

# iterable한 객체들 => range(숫자), str, list, set, tuple, dict ...

print(range(3)) # 0, 1, 2 까지의 숫자가 담긴 iterable 객체 생성

for i in range(3):
    print('hello world', i)

print()
for i in range(5, 8): # 5, 6, 7
    print('두부', i)

print()
for cc in range(4, 15, 3): # 4, 7, 10, 13
    print('라온', cc)

print()
for num in range(10, 0): # 한번도 순환 안함
    print(num)

print()
for num in range(10, 0, -2): # 10, 8, 6, 4, 2
    print(num)

print('\n구구단 2단 출력')
for i in range(1, 10):
    print('2 x', i, '=', 2 * i)

print('\n구구단 2단 ~ 9단 출력')
for i in range(2, 10):
    for j in range(1, 10):
        print(f'{i} x {j} = {i * j}')
    print()

print()
animals = ['모카', '로켓', '두부', '누렁이', '먼지', '라온', '야옹이']

for animal in animals:
    print('I love', animal)

print()
for ch in '한화이글스':
    print(ch)

print()
data = [11, 22, 33, 44]
# [22, 44, 66, 88]  <- 각 원소에 x 2 연산한 결과가 담긴 리스트 만들기
# print(data * 2)

result = []
for d in data:
    result.append(d * 2)
print(result)

print()
data = [11, 22, 33, 44]
# [22, 44]  <-- 짝수만 걸러낸 리스트 만들기

result = []
for d in data:
    if d % 2 == 0:
        result.append(d)
print(result)

result = []
for d in data:
    (d % 2) or result.append(d)
print(result)

print('\n dict와 for문')
# dict 는 for문에서 key 값이 순환됨
my_dict = {'권지연': '모카', '박한별': '로켓', '김용찬': '라온'}

for key in my_dict:
    print(key, ":", my_dict[key])

# dict.keys() : key 들로만 구성된 iterable 객체 리턴
# dict.values() : value 들로만 구성된 iterable 객체 리턴
# dict.items() : key-value 쌍(entry)들로 구성된 iterable 객체 리턴

print()
for value in my_dict.values():
    print(value)

print()
print(my_dict.items()) # (k, v) 들의 iteravle 객체

print()
for item in my_dict.items():
    print(item[0], ':', item[1])

print()
for key, value in my_dict.items(): # unpacking
    print(key, ':', value)

# break, continue 는 for 순환문에서도 동작
print()
for x in range(10):
    print(x, end=' ')
    if x == 5: break

print()
for x in range(10):
    if x % 2 == 0: continue
    print(x, end=' ')

#-------------------------------------------
print('\n🟦 enumerate(iterable)')
# enumerate(iterable)
# (index, data) 쌍의 iterable 객체 리턴

print(animals)

for x in enumerate(animals): # (index, data) 쌍의 iterable 객체
    print(x)

print()
for idx, animal in enumerate(animals):
    print(idx, animals)

# ----------------------------------------------
print("\n🟦 zip()")
# zip(iterable, iterable, ...)
# 매개변수 iterable 데이터들의 각 아이템들을 묶은 tuple들의 iterable 객체 생성

print(zip(['두부', '누렁이', '먼지', '야옹이'], [5, 10, 6, 19]))

print()
for x in zip(['두부', '누렁이', '먼지', '야옹이'], [5, 10, 6, 19]):
    print(x)

print()
for x in zip(['두부', '누렁이', '먼지', '야옹이'], [5, 10, 6, 19], ['F', 'M', 'M', 'F']):
    print(x)








print('\n' * 5, '🟨 프로그램 종료')