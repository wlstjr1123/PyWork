print('\n🟦 sorted() 함수')
#   sorted(iterable, /, *, key=None, reverse=False)
#   https://docs.python.org/ko/3/library/functions.html#sorted

#   iterable 의 항목들을 정렬하여 '리스트'를 리턴
#   key= 에 정렬 조건을 '식' 이나 '함수'로 지정해줄수 있다.
#       함수의 경우 매개변수 1개, 리턴값 1개 형태

#  list.sort() vs sorted()
#     같은점  key= 와 reverse= 매개변수 있다.
#     다른점  
#         list.sort 는 원본 변화  -> None 리턴
#         sorted() 는 원본 변화 없슴 -> 정렬결과 리턴
dataset = [5, 4, 2, 8, 1]
print(dataset)
dataset.sort()
print(dataset)

dataset = [5, 4, 2, 8, 1]
print(sorted(dataset))
print(dataset) # 원본 변화 없다.

print()
dataset = [('c', 400), ('a', 300), ('b', 100), ('d', 200)]
print(dataset)
dataset.sort() # 아이템이 iterable 인 경우 첫번째 원소로 비교
print(dataset)

dataset.sort(key=lambda item: item[1])
print(dataset)

dataset.sort(key=lambda item: item[1], reverse=True)
print(dataset)

print(sorted(dataset, key=lambda item: item[0], reverse=True))


print('\n🟦 dict 정렬하여 출력하기')
# key 로 정렬하여 출력
# value 로 정렬하여 출력

my_dict = {"b": 5, "c": 3, "a": 2}

print(my_dict)

# my_dict.sort() # x

# key 정렬
print(sorted(my_dict)) # ['a', 'b', 'c']


dict_items = my_dict.items() # (k, v0) 쌍의 iterable
sorted_items = sorted(dict_items)
print(sorted_items)

dict_items = my_dict.items() # (k, v0) 쌍의 iterable
sorted_items = sorted(dict_items, key=lambda x: x[1])
print(sorted_items)

dict_items = my_dict.items() # (k, v0) 쌍의 iterable
sorted_items = sorted(dict_items, key=lambda x: x[1], reverse=True)
print(sorted_items)

# value 정렬
print('value 정렬')
print(sorted(my_dict, key=my_dict.get))

for key in sorted(my_dict, key=my_dict.get):
    print(key, my_dict[key])

# --------------------------------------------------------------------
print('-' * 20)
print('\n😊 dict 들을 정렬')
print(sorted([40, 10, 30]))
print(sorted([[40], [10], [30]]))
print(sorted([{40}, {10}, {30}]))
# dict 는 비교연산 지원 안됨 -> 즉 정렬 불가
# print(sorted([{'name': '모카'}, {'name': '야옹이'}, {'name': '먼지s'}]))

from datetime import date
data = [
    {
        'name': 'James',  
        'age': 34,
        'birthdate': date(2021, 3, 4),
        'score': [100, 89, 88],
    },
    {
        'name': 'Amy',
        'age': 41,
        'birthdate': date(2005, 6, 21),
        'score': [56, 13, 97],
    },
    {
        'name': 'Kevin',
        'age': 23,
        'birthdate': date(1999, 11, 5),
        'score': [96, 88, 59],
    },    
]

for d in data: print(d)

# 이름 오름차순 정렬
from pprint import pprint
print('\n이름 오름차순 정렬')
pprint(sorted(data, key=lambda s: s['name']))

print('\n나이 오름차순 정렬')
pprint(sorted(data, key=lambda s: s['age']))

print('\n생일 오름차순 정렬')
pprint(sorted(data, key=lambda s: s['birthdate']))

print('\n국어점수 오름차순 정렬')
pprint(sorted(data, key=lambda s: s['score'][0]))

print('\n평균 내림차순 정렬')
pprint(sorted(data, key=lambda s: sum((s['score'])) / len(s['score']), reverse=True))



print('\n' * 5, '🟨 프로그램 종료')



































