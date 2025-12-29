# 선택제어문 - 자가진단 6
# https://jungol.co.kr/problem/9236?cursor=MTYsMywxMw==

a, b = input().split()

if a == 'M':
    if int(b) >= 19:
        print('MAN')
    else:
        print('BOY')
else:
    if int(b) >= 19:
        print('WOMAN')
    else:
        print('GIRL')