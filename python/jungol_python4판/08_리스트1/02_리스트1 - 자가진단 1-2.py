# 리스트1 - 자가진단 1-2
# https://jungol.co.kr/problem/9352?cursor=MTYsOCwy

my_list = []
for i in range(5):
    num = input()
    my_list.append(num)

print(" ".join(my_list[::-1]))