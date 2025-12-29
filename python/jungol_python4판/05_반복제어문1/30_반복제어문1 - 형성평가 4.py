# 반복제어문1 - 형성평가 4
# https://jungol.co.kr/problem/9286?cursor=MTYsNSwzMA==


num1 = int(input())
num2 = int(input())
li = []
while num2 <= num1:
    li.append(str(num2 * num2))
    num2 += 1

print(" ".join(li))