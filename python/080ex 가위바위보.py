import random
print('가위 바위 보 게임')

# 메뉴 보여주기
def show_menu():
    print('-------------')
    print('[1] 가위')
    print('[2] 바위')
    print('[3] 보')
    print('[0] 종료')
    print('-------------')
    print('선택:')


# 사용자 입력을 받아 리턴
# 입력허용: 1, 2, 3, 0
# 허용하지 않는 값 입력시 재입력 유도
def input_choice():
    result = -1
    while True:
        game = input()

        if game in ['0', '1', '2', '3']:
            result = int(game)
            break
        else:
            print('다시 입력하세요~')

    return result

# 컴퓨터 선택:   
#  램덤으로 리턴
#  리턴값:  1 - 가위,  2- 바위,  3 - 보
def computer_select():
    return random.randint(1, 3)

# 컴퓨터와 사용자의 선택 보여주기
def display_choice(user_value, computer_value):
    game = {
        1: '가위',
        2: '바위',
        3: '보'
    }
    print('사용자 vs. 컴퓨터')  
    print(f'{game[user_value]} vs. {game[computer_value]}')

# 가위바위보 결과 보여주기
def compute_result(user_value, computer_value):
    if user_value == computer_value:
        print('비겼습니다.')
    elif ((user_value == 1 and computer_value == 3) 
        or (user_value == 2 and computer_value == 1)
        or (user_value == 3 and computer_value == 2)):
        print('User Win!')
    else:
        print('Com Win!')

"""
아래 코드는 건드리지 마세요
"""
while True:
    show_menu()   # 메뉴보여주기

    user_choice = input_choice() # 사용자 입력
    if user_choice == 0:
        break  # 0 이변 종료
    
    # 컴퓨터 선택:   1 - 가위,  2- 바위,  3 - 보
    computer_choice = computer_select()
    display_choice(user_choice, computer_choice) # 양측의 선택 보여주기
    compute_result(user_choice, computer_choice) # 승부결과 보여주기    

