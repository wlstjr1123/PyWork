import requests
import time
import pandas as pd

key = '6f6f537761776c733432786762436a'
date = '20251030'
end_index = 20

req_type = 'json'
url = f'http://openapi.seoul.go.kr:8088/{key}/{req_type}/CardSubwayStatsNew/1/{end_index}/{date}'

response = requests.get(url)

data = response.json()

result = [
    {
        '호선': row['SBWY_ROUT_LN_NM'],
        '역명': row['SBWY_STNS_NM'],
        '승차인원': int(row['GTON_TNOPE']),
        '하차인원': int(row['GTOFF_TNOPE']),
    }
    for row in data['CardSubwayStatsNew']['row']
]

df = pd.DataFrame(result)
t = time.strftime('%Y%m%d%H%M%S', time.localtime())

filename = f'seouldata{t}.xlsx'

import os
save_path = os.path.join(os.getcwd(), filename)

df.to_excel(save_path)

# 크롤링 로그
with open('seouldata-log.txt', 'a', encoding='utf-8') as f:
    f.write(f'{filename} 크롤링 성공\n')
