num = int(input())

for i in range(1, num + 1):

    digit_check_num = 1
    check = False
    for _ in range(len(str(i))):
        digit = (i // digit_check_num) % 10
        if digit in [3, 6, 9]:
                check = True
                break
            
        digit_check_num *= 10

    if check:
        if i % 10 == 0:
            print(f'{'*':<{len(str(num))}}')
        else:
            print(f'{'*':<{len(str(num))}}', end=' ')
    else:
        if i % 10 == 0:
            print(f'{i:<{len(str(num))}}')
        else:
            print(f'{i:<{len(str(num))}}', end=' ')