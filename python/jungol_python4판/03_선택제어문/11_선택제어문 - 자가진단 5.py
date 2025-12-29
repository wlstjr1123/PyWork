# 선택제어문 - 자가진단 5
# https://jungol.co.kr/problem/9234?cursor=MTYsMywxMQ==

a, b = map(float, input().split())

if a >= 4.0 and b >= 4.0:       # 조건식 1
    print('A grade')            # <- 조건식 1 이 '참' 인경우 수행블럭
elif a >= 3.0 and b >= 3.0:     # 조건식 2 (조건식1은 거짓)
    print('B grade')            # <- 조건식2 가 '참' 인 경우 수행블럭
else:
    print('F grade')