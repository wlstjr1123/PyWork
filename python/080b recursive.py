# 🟦 재귀호출 (recursive call)
#- 함수가 자기 자신을 다시 호출하는 구조
#- 장점: 프로그램을 구조적으로 작성, 복잡한 문제를 단순화! 추상화!
#- 단점; 메모리 부담 발생

def recursive(n):
    print(n, end = ' ')
    # 함수 안에서 자기자신을 호출
    recursive(n + 1)
    print('종료')

# recursive(1)

# recursive(1)  # 에러 RecursionError: maximum recursion depth exceeded while calling a Python object

# recursive(1)
#      -> recursive(2)
#             -> resursive(3)
#                       .....
#            RecursionError: 


"""
factorial
0! = 1


n! = n * (n - 1) * (n - 2) * ..... * 1
n! = n * (n - 1)!  <- 재귀적인 정의
"""

def factorial(n):
    print(f'factorial({n}) 호출')
    
    if n == 0: 
        return 1 # <= 종료조건 -! = 1
    else:
        result = n * factorial(n - 1)
    
    print(f'factorial({n}) 리턴')
    return result # 재귀 호출

factorial(4)

# for i in range(1, 11):
#     print(f'{i}! =', factorial(i))

num = int(input())

def div2(n):

    if n == 0:
        return n
    
    div2(n // 2)
    print(n, end=' ')

div2(num)

def print_num(n):

    if n < 1: return

    print(n // 2)
    print(n, end=' ')
