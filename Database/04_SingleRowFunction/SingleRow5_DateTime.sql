-- 현재 시간
SELECT now(); -- DATETIME
SELECT curdate(); -- DATE
SELECT CURRENT_TIMESTAMP;

SELECT now()
    , now() + 1
    , now() + 60;

-- 날짜 더하기, 빼기
-- DATE_ADD(date, INTERVAL 계산수 계산형식)
-- DATE_SUB(date, INTERVAL 계산수 계산형식)
-- 계산형식이란 월,일,시간 중 어떤걸 더할꺼냐를 선택하는 것이다.

SELECT
    now()
    , date_add(now(), INTERVAL 1 MONTH)
    , date_add(now(), INTERVAL -1 MONTH)
    , date_add(now(), INTERVAL -30 DAY)
;

-- 날짜 차이 계산
-- DATEDIFF(날짜1, 날짜2); : 일 차이
-- TIMESTAMPDIFF(단위, 날짜1, 날짜2); : 연, 분기, 월, 주, 일, 시, 분, 초  .. 차이

-- 단위
-- SECOND : 초
-- MINUTE : 분
-- HOUR : 시
-- DAY : 일
-- WEEK : 주
-- MONTH : 월
-- QUARTER : 분기
-- YEAR : 연

SELECT now() "오늘"
    , datediff(now(), '2025-08-27') " 수업시작한지"
    , timestampdiff(SECOND, '2025-08-27 09:00:00', now())
;

-- #4501) t_professor 테이블에서 오늘(now())을 기준으로
SELECT name
    ,now() 오늘
    , hiredate 입사일
    , timestampdiff(YEAR, hiredate, now()) 근속연수
    , timestampdiff(MONTH, hiredate, now()) 근속개월
    , timestampdiff(DAY, hiredate, now()) 근속일
FROM t_professor;

SELECT *
FROM t_professor;