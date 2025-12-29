#  최종 결과물은 reduce() 의 리턴값이 되도록 해보세요
#  for, while, if 금지!  (삼항연산자 Conditional Expression 은 가능)

# 응용
# CSV 파일 데이터의 형태에서
data = """height,weight,label
140,45,normal
145,72,fat
150,61,fat
137,56,fat
192,48,thin
175,77,fat"""
print(data)


# 아래와 같은 리스트로 만들어 출력하세요
# [[140.0, 45.0, 'normal'],
#  [145.0, 72.0, 'fat'],
#  [150.0, 61.0, 'fat'],
#  [137.0, 56.0, 'fat'],
#  [192.0, 48.0, 'thin'],
#  [175.0, 77.0, 'fat']]

from functools import reduce
import pprint

pprint.pprint(
    reduce(
        lambda x, y: x.append(
            reduce(
                lambda a, b: (a.append(float(b)) if b.isnumeric() else a.append(b)) or a,
                y.split(','),
                []
            )
        ) or x,
        data.split('\n')[1:],
    []
    )
)