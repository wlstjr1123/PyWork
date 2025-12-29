#  정규표현식
#  ^   문자열 시작
#  $   문자열 종료
#  .   임의의 문자 [단 ‘'는 넣을 수 없습니다.]
#  *   앞 문자가 0개 이상의 개수가 존재할 수 있습니다.
#  +   앞 문자가 1개 이상의 개수가 존재할 수 있습니다.
#  ?   앞 문자가 없거나 하나 있을 수 있습니다.
#  []  문자의 집합이나 범위를 표현합니다. -기호를 통해 범위를 나타낼 수 있습니다. ^가 존재하면 not을 나타냅니다.
#  {}  횟수 또는 범위를 나타냅니다.
#  ()  괄호안의 문자를 하나의 문자로 인식합니다. (그룹)
#  |  패턴을 OR 연산을 수행할 때 사용합니다.
#  \s  공백 문자
#  \S  공백 문자가 아닌 나머지 문자
#  \w  알파벳이나 숫자
#  \W  알파벳이나 숫자를 제외한 문자
#  \d  [0-9] 숫자
#  \D  숫자를 제외한 모든 문자
#  (?i)  대소문자를 구분하지 않습니다

import re

def regExpTest(regex, input_list):
    
    for s in input_list:    
        print("[정규표현식 매칭 테스트]-----------------")
        print("정규표현식: " + regex)
        print("입력문자열: " + s)
        
        match_count = 0
        for match in re.finditer(regex, s):
            match_count += 1
            print(f'   👌매치{match_count}: {match.group()} {match.span()}')
            
            # 그룹이 있다면 그룹별로 출력하기
            group_size = len(match.groups())
            for i in range(1, group_size + 1):
                print(f'\t    group{i}: {match.group(i)} ({match.start(i)} - {match.end(i)})')
                
            
        
        if match_count == 0: print("   ❤️Ⅹ매치 없슴Ⅹ")
        print()

title = '^ : 이 문자열로 시자되는 패턴'
regex = r'^The' # The 로 시작하는 문자열 패턴
input_list = [
    "The Things",       # 매칭
    "On The Things",    # X
    " The The The",     # X
    "The The The",      # 매칭 The(0, 3)
]

title = "$ : 문자열의 마지막이 이 문자열로 마무리 됨"
regex = r"Man$"   # Man 으로 끝나는 문자열
input_list = [
    "SuperMan",     # 매칭
    "AquaMan",      # 매칭
    "WonderWoman",  # x
    "WonderWoMan",  # 매칭
    "PostMan "      # x
]

title = "^표현식$ : 정확하게 전체패턴매칭되는 문자열";
regex = r'^SuperMan$'
input_list = [
    "SuperMan",
    "Super Man",
    " SuperMan",
    "SuperMan "
]

title = " . : 어떤 문자든지 임의의 '한문자'를 말한다.꼭 하나의 문자와 매칭";
regex = r"x.z"
input_list = [
    "xyz",
    "xxzdfdk",
    "aa10x9zbxbz",
    "xz",
    "90x zxx_zdf",
    "xbz",
    "xyyz"
]

title = " * : 바로 앞의 문자가 없거나 한개 이상의 경우를 매칭"
regex = r"ab*"
input_list = [
    "a",  # 1
    "abc", # 2
    "ab", # 3
    "abbbaaaabababbab", # 4 8개 -> abbb, a, a, a, ab, ab, abb, ab
    "bbba",  # 5
    "cdef"  # 6    
]

title = " + : 바로 앞의 문자가 한개 혹은 그 이상을 매칭"
regex = r'ab+'
input_list = [
    "a",  
    "abc",
    "ab", 
    "abbbaaaabababbab",
    "bbba",
    "cdef" 
]

title = " ? : 바로 앞의 문자가 한개 있거나 없는것을 매칭"
regex = r'ab?'
input_list = [
    "a",   
    "abc", 
    "kkabcc",
    "abbbaaaabababbab", 
    "bbba" 
]

title = " [] : 안에 존재하는 문자들중 한 문자만을 매칭"
regex = r'[abc]'  # a 또는 b 또는 c  중에 한 문자에 매칭
input_list = [
    "able",   # 
    "bible",  # 
    "cable",  # 
    "xenosys",  # 
] 

regex = r'[abc]+'
regex = r'[a-z]+'

input_list = [
    "abc100",    # 
    "abcDefGHIUJ-KLM123opQrstuz"   # 4개
]

regex = r'[a-zA-Z]+'
regex = r'[a-zA-Z0-9]+'
regex = r'[a-zA-Z0-9-]+'
regex = r'[^a-z]+' # a ~ z 를 제외한 다른 문자에 매칭

title = " {} : 앞에 있는 문자나 문자열의 등장개수를 정함"
regex = r"ab{2}"; # a 로 시작하고 b가 x2번 등장하는 패턴
input_list = [
    "abb",
    "abbb",
    "abbbabbbbbbbbabaabab",
]


regex = r'ab{2,}' # b 가 2개이상의 패턴에 매칭
regex = r'ab{3,5}' # b 가 3개에서 5개까지

title = " () : ()안에 있는 글자들을 그룹화 "
regex = "a(bc)*";   # (bc) 가 없거나 하나 이상
input_list = [
    "abc",
    "abcbcbbac",
    "abcabcabc",
]

title = " | : OR 연산자  역할"
regex = r"a|b"   # a 또는 b 둘중 하나
input_list = [
    "a",
    "b",
    "ab",
    "xyz"
]
regex = r'(a|b)+'

title = "(?i)  : 대소문자 구분안하고 매칭 ";  # Python ONLY
regex = r"(?i)abc"
input_list = [
    "abc",
    "Abc",
    "ABC",
]

title = r"\s : 공백,  \S : 공백아닌 문자"
regex = r'\s+'
input_list = [
    "Hello My World",
    "He \tllo My World",
    "\n\t Hello My World\n\n",
]

regex = r'\S+'

title = r"\w : 알파벳이나 숫자, \W 알파벳이나 숫자를 제외한 문자"
regex = r'\w+'
input_list = [
    "This is 2022-09-23 !!"
]

regex = r'\W+'

title = r"\d : [0-9] 숫자, \D 숫자를 제외한 모든 문자"
regex = r'\d+'

regex = r'\D+'

title = "escaped character 매칭 시키기"
regex = r'.+' # 전체 문자가 매칭된다...
regex = r'[.]+'
regex= r'\.+'
input_list = [
    "My name is .."
]







print(title)
regExpTest(regex, input_list)

print('\n' * 5, '🟨 프로그램 종료')