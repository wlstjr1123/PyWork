"""
문제
10개의 정수를 입력받아 입력받은 수들 중 짝수의 개수와 홀수의 개수를 각각 구하여 출력하는 프로그램을 작성하시오.

입력 예]
10 20 30 55 66 77 88 99 100 15

출력 예]
even : 6
odd : 4

"""
even = 0
odd = 0
check = True
while check:
    nums = list(map(int, input('10개의 정수 : ').split()))

    if len(nums) == 10:
        check = False
        for i in nums:
            if i % 2 == 0:
                even += 1
            else:
                odd += 1
    else:
        print('정수가 10개가 아닙니다. 다시입력해주세요.')

print(f'even : {even}')
print(f'odd : {odd}')