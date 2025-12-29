-- 묵시적 자동 형변환 발생 예
SELECT 1 + '1';

-- 실제로는 아래와 같이 형변환 함수를 통해 동작.
SELECT 1 + CAST('1' AS SIGNED);

-- 문자열 연결연산은?
SELECT CONCAT(1, '1');

-- 묵시적 형변환은 편한것 같지만,
-- 튜닝에서 뜻하지 않은 성능저하를 가져올수 있다.


-- 명시적 형변환
-- CAST(expr AS type)
-- CONVERT(expr, type)

SELECT 38.8, CAST(38.8 AS CHAR);

-- SIGNED [INTEGER]
-- UNSIGNED [INTEGER]
-- DECIMAL[(M[,D])]

-- CHAR[(N)] [charset_info]
-- NCHAR[(N)]

-- DATE
-- TIME
-- DATETIME

-- BINARY[(N)]

-- JSON

# 시간 -> SINGED 타입
SELECT CAST(now() AS SIGNED);
SELECT CONVERT(now(), SIGNED);

# 숫자 -> 날짜
SELECT CAST(20030907 AS DATE);
SELECT CONVERT(20030907, DATE);

# 숫자 -> 문자열 타입
SELECT CAST(20200101030330 AS CHAR);
SELECT CONVERT(20200101030330, CHAR);

SELECT CAST('A' as SIGNED);

SELECT 1 + 'A';

-- ------------------------------
-- 날짜 에서 원하는 값을 숫자로 변환
SELECT year(now()), MONTH(now()), DAY(now()), weekday(now()), HOUR(now()), MINUTE (now()), SECOND(now());


-- ################################################
-- 날짜 --> 원하는 포맷의 문자로 리턴
-- DATE_FORMAT() 함수
-- https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html

SELECT DATE_FORMAT(now(), '%Y%m%d');
SELECT DATE_FORMAT(now(), '%Y-%m-%d %H:%i:%s');
SELECT DATE_FORMAT(now(), '%Y년%m월%일 %H시%i분%초');

-- #4302
SELECT name, birthday
FROM t_student
WHERE MONTH(birthday) = 3;

-- ################################################
-- format() 함수
-- 숫자 를 포맷팅하여 문자로 리턴
-- FORMAT(number, decimal_places)

-- 참조: https://www.w3schools.com/sql/func_mysql_format.asp

-- 숫자 세자리마다 콤마 찍기
SELECT 1234567, format(1234567, 0);
SELECT format(250500.5634, 0);
SELECT format(250500.5634, 2);

-- #4503
SELECT name, format(pay * 12 + ifnull(bonus, 0), 0) 연봉
FROM t_professor
WHERE deptno = '101';

-- #4304
SELECT name, hiredate, format(pay * 12 + ifnull(bonus, 0), 0) 연봉, format((pay * 12) * 1.1, 0) `인상후`
FROM t_professor
WHERE year(hiredate) < 2000;

