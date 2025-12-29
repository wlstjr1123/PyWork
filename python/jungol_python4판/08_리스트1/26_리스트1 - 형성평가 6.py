# 리스트1 - 형성평가 6
# https://jungol.co.kr/problem/9374?cursor=MTYsOCwyNg==


odd = []
even = []

for i in range(100):
    num = int(input())

    if num == 0:
        break

    if (num % 2 == 0):
        even.append(num)
    else:
        odd.append(num)

print(f'odd = {odd}')
print(f'even = {even}')