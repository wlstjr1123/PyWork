# Magic Method
#   special method 라고도 한다 https://docs.python.org/3/reference/datamodel.html#specialnames

# Magic Method 매직 메소드란?
# 클래스안에 정의할 수 있는 스페셜 메소드이며 클래스를 int, str, list등의 파이썬의 빌트인 타입(built-in type)과 같은 작동을 하게 해준다.
# +, -, >, < 등의 오퍼레이터에 대해서 각각의 데이터 타입에 맞는 메소드로 오버로딩하여 백그라운드에서 연산을 한다.
# __init__이나 __str__과 같이 메소드 이름 앞뒤에 더블 언더스코어("__")를 붙인다.

# special method 라고도 한다 https://docs.python.org/3/reference/datamodel.html#specialnames

"""

연산자     메소드                     설명
─────────────────────────
         <binary operator>

 +      __add__(self, other)         덧셈
 *      __mul__(self, other)         곱셈
 -      __sub__(self, other)         뺄셈
 /      __truediv__(self, other)     나눗셈
 //     __floordiv__(self, other)
 %       __mod__(self, other)             나머지
 **      __pow__(self, other[, modulo])
 >>      __lshift__(self, other)
 <<      __rshift__(self, other)
 &       __and__(self, other)
 ^      __xor__(self, other)
 |      __or__(self, other)


             <Extended operator>
+=         __iadd__(self, other)
-=         __isub__(self, other)
*=         __imul__(self, other)
/=         __idiv__(self, other)
//=        __ifloordiv__(self, other)
%=         __imod__(self, other)
**=        __ipow__(self, other)
<<=        __ilshift__(self, other)
>>=        __irshift__(self, other)
&=         __iand__(self, other)
^=         __ixor__(self, other)
|=         __ior__(self, other)

        <unary operators>
-
+
abs()
~
complex()
int()
long()
float()
oct()
hex()



 <       __lt__(self, other)         작다(미만)
 <=      __le__(self, other)         작거나 같다(이하)
 ==      __eq__(self, other)         같다
 !=      __ne__(self, other)         같지 않다
 >      __gt__(self, other)          크다(초과)
 >=     __ge__(self, other)          크거나 같다(이상)
 [index]   __getitem__(self, index)   인덱스 연산자
 in       __contains__(self, value)   멤버 확인
 len     __len__(self)                요소 길이
 str      __str__(self)                문자열 표현


         __init__
         __del__
         __new__

         __repr__(self)              representative form
 """

# TODO
file_path = r'C:\KDT2508\dataset\titanic.csv'

survived_idx = ''
pclass_idx = ''
result = {}
with open(file_path, 'r', encoding='utf8') as f:
    titles = f.readline().strip().split(',')
    survived_idx = titles.index('Survived')
    pclass_idx = titles.index('Pclass')

    for data in f:
        d = data.strip().split(',')
        result[d[pclass_idx]] = (result[d[pclass_idx]][0] + 1,  result[d[pclass_idx]][1] + 1)