# *******************************
# 문장에서 각 단어 첫글자만 대문자 만들기
# 

data = [
    "  i am a   PROGRAMMER",     # -> I Am A Programmer
    "  THAT ELEPHANT IS BIG  ",  # -> That Elephant Is Big
]

def letterCapitalize(sentence):

    d = sentence.strip().lower().split()

    word = ' '.join(list(map(lambda x: x[0].upper() + x[1:], d)))
    
    return word

print(list(map(letterCapitalize, data)))


# ↓ 결과 ['I Am A Programmer', 'That Elephant Is Big']