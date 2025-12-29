# 리스트1 - 형성평가 5
# https://jungol.co.kr/problem/9373?cursor=MTYsOCwyNQ==

result = []
cnt = 0
hap = 0
for i in range(100):
    num = int(input())

    if num == 0:
        break

    if num % 5 == 0:
        result.append(num)
        cnt += 1
        hap += num

print(result)
print(f'CNT: {cnt}')
print(f'HAP: {hap}')
print(f'AVG: {(hap / cnt):.1f}')
