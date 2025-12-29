# *******************************
# 단어의 앞글자로만 만들어진 문자열 생성
# 

data = [
    "The community at Code States might be the biggest asset", # -> TcaCSmbtba
    "i am a PROGRAMMER",     # -> iaaP
    "THAT ELEPHANT IS BIG",  # -> TEIB
]

def makeString(sentence):
    d = sentence.strip().split()

    word = ''.join(list(map(lambda x: x[0], d)))
    
    return word
    
print(list(map(makeString, data)))

# ↓ 결과 ['TcaCSmbtba', 'iaaP', 'TEIB']