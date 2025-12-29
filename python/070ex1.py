# 정수를 계속해서 입력받다가, 0 이 입력되면
# 그때까지의 정수의 '합' 과 '평균' 을 출력 

"""
[입력예]
10
20
30
0

[출력예]
합: 60
평균: 20.0

"""
sum = 0
count = 0
while True:
    num = int(input())

    if num == 0: # 무한루프 종료조건
        break

    count += 1
    sum += num
    
avg = sum / count
print(f'합: {sum}')
print(f'평균: {avg:.1f}')
