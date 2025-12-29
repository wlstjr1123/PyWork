# 파이썬 설치시 '기본적'으로 설치된 라이브러리로부터 사용 가능한 함수들

# 라이브러리(library) 란 파이썬 프로그래밍에 사용가능한 프로그램을을 모아놓은 것.

# https://docs.python.org/3/library/index.html    <-- Python Standard Library



# 시간관련

# 주요객체
#   time
#   struct_time
#   timestamp (float 값)
#   datetime 객체
#   timedelta (경과 시간)


# 변환하기
#   str ↔ timestamp
#   str ↔ datetime
#   timestamp ↔ datetime

print('\n😊 time 모듈')
import time

data = [
    time.time(), # 1970.1.1 00:00:00 초 기준으로 경과한 시간 (초)   타임스탬프(time stamp) 라고도 한다
    t := time.localtime(), #   '현재' 연,월,일, 시,분,초 요일 정보 등을 담고 있다 -> struct_time
    t.tm_year,
    t.tm_mon,
    t.tm_mday,
    time.localtime(time.time()),
    time.localtime(0), # 0 이면 0시 0분 0초 아닌가?  그런데 9시 라 나온다!  왜?  세계표준시 (UTC) 기준  Asia/Seoul 시간은 +9시간이기 때문

    # struct_time 객체
    #  tm_mon, tm_mday, tm_hour, tm_min, tm_sec, tm_wday 요일, tm_yday, tm_isdst
    time.struct_time((2025, 9, 4, 16, 16, 42, 3, 2, 100)),
    s := time.struct_time((2025, 9, 40, 16, 16, 42, 3, 2, 100)),

    # mktime(struct_time)  : struct_time 객체를 time_t 타임스탬프 값으로 변환
    ts := time.mktime(s),
    time.localtime(ts),

    # 비교연산
    t1 := time.localtime(0),
    now_time := time.localtime(),
    t1 < now_time,
    t1 > now_time,

    # timestamp 를 str 으로 변환
    time.strftime('%x', now_time), # mm/dd/yy
    time.strftime('%c', now_time), # Thu Sep  4 16:27:27 2025
    time.strftime('%x'), # 두번째 매개변수 없으면 현재시간으로 동작
    time.strftime('%Y-%m-%d %H:%M:%S'),
    time.strftime('%Y년%m월%d일 %H시%M분%S초'),
]

for d in data: print(d)

# sleep() 함수 : 일정시간 delay
# for i in range(5):
#     print(i)
#     time.sleep(2) # 2초 delay

print('\n😊 datetime 모듈')
import datetime

data = [
    # datetime() : 특정 date&time 정보를 가진 객체 생성
    dt := datetime.datetime(year=2025, month=8, day=21),
    type(dt),

    # String 값을 datetime object로 변경하는 방법 
    date_string := '2018-07-23 18:59:09',
    dt1 := datetime.datetime.strptime(date_string, '%Y-%m-%d %H:%M:%S'),

    date_string := '2018-09-04 16:39:21',
    dt2 := datetime.datetime.strptime(date_string, '%Y-%m-%d %H:%M:%S'),

    # timestamp -> datetime
    timestamp := 1463460958000,
    dt3 := datetime.datetime.fromtimestamp(timestamp / 1000), # s <- ms

    # datetime -> struct_time
    dt3.timetuple(),

    # datetime -> timestamp
    time.mktime(dt3.timetuple()),

    # datetime 과 비교연산
    dt1 > dt2,
    dt1 < dt2,
    
]
for d in data: print(d)


print('\n😊 경과시간측정')
# 경과시간을 시:분:초  로 나타내려면?

# 물론 일일히 계산 할수도 있다.. 3600 나눈몫이 경과 시간이고..
# 다시 나머지로... 분, 초 계산하고

# 그러나, 파이썬에서는 이를 위한 timedelta 객체가 있다

# 경과시간 (elapsed time) 측정하기
""" 
start_time = time.time()

for i in range(5):
    print(i)
    time.sleep(2)

end_time = time.time()

elapsed_time = end_time - start_time # 경과 시간
print("--- {} 초 경과 ---".format(elapsed_time)) 
"""

from datetime import timedelta
from datetime import date
elapsed_time = 10.004943132400513
data = [
    timedelta(seconds= elapsed_time),
    timedelta(seconds= 45632),
    td := timedelta(days=2, hours=3, minutes=30, seconds= 86541),
    td.seconds, # day 를 제외한 시간을 -> 초
    td.days, # day 
    td.total_seconds(), # 전체경과시간을 -> 초

    # 날짜와 더하기 / 빼기
    now := datetime.datetime.now(),
    f'현재: {now}',

    # 5일 뒤
    f'5일 뒤: {now + timedelta(days=5)}',
    f'30일 뒤: {now + timedelta(days=30)}',
    f'30일 전: {now + timedelta(days=-30)}',

    # date 객체까지 뺄셈하며 => timedelta 결과
    d1 := date(2025, 9, 5),
    d2 := date(2025, 8, 27),
    f'd1={d1} d2={d2}',
    diff := d1 - d2, # tiledelta 객체
    f'diff={diff} {type(diff)}',

    # timedelta 끼리 연산
    td1 := timedelta(days=3, hours=4),
    td2 := timedelta(days=1, hours=2),

    td1 + td2,
    td1 - td2,
    td1 * 2,
    td1 / 2,
    td1 / td2,
    
]
for d in data: print(d)




print('\n' * 2, '🟨 프로그램 종료')