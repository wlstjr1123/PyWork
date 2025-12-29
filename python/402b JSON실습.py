# 직방 데이터 매물 정보
# 
# 데이터셋: zigbang_data.json

# 위 json 파일을 읽어들여 각 매물의 
#   '매물명', '월세(rent)', '보증금(deposit)'  정보를 출력하세요
#   '매물명' 은 최대 20글자까지만 출력하세요 

# 맨 앞에는 일련번호 1 ~ 60
"""
[출력예시]

1	한 눈에 딱 병점원룸 단기월세	45	50
2	위치좋고 1세대1주차 가능한 준신축 	0	14000
3	병점역 인근 전세대출 가능한 완전 풀	0	12000
4	1.5룸을 전세로~~전세자금대출 받으	0	8000
5	전세자금대출가능한 투룸으로 깨끗	0	11000

...

57	신축,복층형구조,병점역,홈플러스옆,편	40	1000
58	내맘을 올킬할 병점역원룸,병점원룸 신	43	500
59	블링블링 신축 첫입주! 병점역 복층 	0	18000
60	뭣이 중헌디!  쾌적한실내	37	500
"""

import os
import json

jsonfile = os.path.join('data', 'zigbang_data.json')

data = {}
with open(jsonfile, "r", encoding='UTF8') as f:
    data = json.load(f)

for idx, d in enumerate(data['items']):
    print(f'{idx + 1} {d['item']['title']}  {d['item']['rent']}    {d['item']['deposit']}')
