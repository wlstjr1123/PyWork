# *******************************
# 연속 중복되지 않는 글자 출력
# 

data = [
    "all good tree",    # ['a', 'l', ' ', 'g', 'o', 'd', ' ', 't', 'r', 'e']
    "AAA AAAA AA AAA",  # ['A', ' ', 'A' ,' ', 'A', ' ', 'A']
    "i AM a BOY",       # ['i', ' ', 'A', 'M',' ', 'a', ' ', 'B', 'O', 'Y']    
]

def uniqueInOrder(sentence):
    result = []

    result.append(sentence[0])
    d = sentence[0]
    for i in sentence[1:]:
        if d != i:
            result.append(i)

        d = i
    
    return result
    
for s in data:
    print(uniqueInOrder(s))

# ↓ 결과 
# ['a', 'l', ' ', 'g', 'o', 'd', ' ', 't', 'r', 'e']
# ['A', ' ', 'A' ,' ', 'A', ' ', 'A']
# ['i', ' ', 'A', 'M',' ', 'a', ' ', 'B', 'O', 'Y']   