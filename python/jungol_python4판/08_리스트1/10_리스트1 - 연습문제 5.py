# 리스트1 - 연습문제 5
# https://jungol.co.kr/problem/7103?cursor=MTYsOCwxMA==

A = []
B = []
C = []
for i in range(5):
    add = int(input())
    A.append(add)

B = A.copy()
C = A[::-1]
print(C)

for i in range(3):
    num = int(input())
    B.append(num)

print(B)
print(A)
