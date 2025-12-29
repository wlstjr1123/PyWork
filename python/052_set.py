# 🟦 여러개의 데이터를 담는 집합 데이터 타입들..
#1. list   :  순서있다.  중복허용,  mutable
#2. tuple  :  순서있다,  중복허용,  immutable
#3. set : 순서없다,  중복허용안함
#4. dict : key, value 쌍으로 구성,  (Python 3.7 부터 key 저장순서 유지됨)

# set
# 만드는 방법
# 1.set(iterable)  함수로 만들수도 있고
# 2. {  } 으로 만들수도 있다.

animals = {'dog', 'dog', 'cat', 'bird'}
print(animals, type(animals), len(animals))

# print(animals[0]) # TypeError: 'set' object is not subscriptable

str1 = "aaaabbbccccddaaabbb"
print(list(str1))
print(tuple(str1))
print(set(str1))

animals = ['dog', 'dog', 'cat', 'bird']
# list 에서 중복된 데이터 제거하고 싶다면?
print(list(set(animals)))

# 빈 set 만들기
a = []
a = ()
a = {} # <- 이건 dict 다!
a = set()
print(a, type(a), len(a))

#   add(),  remove()
#   추가    제거
a.add('dog')
print(a)
a.add('라온')
print(a)

a.remove('dog')
print(a)

# a.remove('누렁이') # KeyError: '누렁이' -> 없는 데이터를 제거하려고하면 에러

print('라온' in a)




print('\n' * 5, '🟦 프로그램 종료')