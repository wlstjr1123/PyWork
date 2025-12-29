# *******************************
# isogram : 중복글자 없는 단어
# isogram 여부 판단하기 (true/false)
# 

data = [
    "Dermatoglyphics", # -> True
    "programmer",      # -> False
    "Cocktail",        # -> False  대소문자 동일
    "isogram",         # -> True
]

def isIsogram(word:str):
    d = word.strip().lower()
    check_value = False
    for ch in d:
        if d.count(ch) > 1:
            check_value = True
            break
    
    return not check_value
    
print(list(map(isIsogram, data)))

# ↓ 결과 [True, False, False, True]