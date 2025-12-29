# *******************************
# 가장 긴 단어 찾기
# 

data = [
    "   I am a Student",        # ->  Student
    "That elephant is big  ",  # -> elephant
]

def longestWord(sentence):
    
    words = sentence.strip().split()
    max_word = words[0]

    for w in words[1:]:
        if len(max_word) < len(w):
            max_word = w
    
    return max_word


print(list(map(longestWord, data)))

# ↓ 결과 ['Student', 'elephant']

# data = [10, 3, 5, 23, 1, 45, 9]

# max = data[0]
# for num in data[1:]:
#     if max > num:
#         max = num

# print(max)