# 리스트1 - 형성평가 1
# https://jungol.co.kr/problem/9369?cursor=MTYsOCwyMQ==
li = []

for i in range(100):
    num = int(input())
    if num == -1:
        break

    li.append(num)

str_li = [
    str(i)
    for i in li[-3:]
]

print(' '.join(str_li))