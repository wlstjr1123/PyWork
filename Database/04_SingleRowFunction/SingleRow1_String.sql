SELECT 'Hello', lower('Hello'), upper('Hello');

-- t_student 테이블 : 1전공(deptno1) 이 201번인 학생들의
-- ID를 이름과 함께 소문자, 대문자로 출력 / upper() 사용

SELECT name, id, lower(id) 소문자, upper(id) 대문자
FROM t_student;

-- length()
SELECT length('Hello'), length('java'), length('박한별'); -- -byte 단위 개수

SELECT char_length('Hello'), char_length('박한별');

-- t_student 테이블 :
-- ID가 9글자 이상인 학생들의
-- 이름과 ID 와 글자수 출력 / length() 사용

SELECT name, id, length(id) 글자수
FROM t_student
WHERE length(id) >= 9; -- 단일행 함수는 WHERE 조건절에서 사용 가능

# SELECT name, id, length(id) 글자수
# FROM t_student
# WHERE 글자수 >= 9; -- WHERE 절에서 별명 사용 불가

-- ----------------------------------
-- concat(문자열, 문자열, ...)

-- t_professor 테이블 :  101번 학과 (deptno) 의 교수들의 이름(name)과 직급(position)을
-- 하나의 컬럼으로 출력하세요.  컬럼명은 "교수님명단" / concat() 사용

SELECT concat(name, ' ', position) 교수님명단
FROM t_professor;

-- -------------------------------------------
-- SUBSTR 함수
-- 구문: SUBSTR( '문자열' 또는 컬럼명,   시작위치,  추출할 글자수 )
-- 문자열에서 특정 길이의 문자를 추출할 때 사용하는 함수
-- 시작위치, 음수 가능.
-- ★ 시작 인덱스가 1부터 시작한다 (인덱스는 1부터 시작)

SELECT SUBSTR('ABCDE', 2, 3);
SELECT SUBSTR('ABCDE', 2);
SELECT SUBSTR('ABCDE', 20, 3); -- empty 문자열 (에러 아니다, NUL 도 아니다!)
SELECT SUBSTR('ABCDE', -2, 2);

-- #4107
SELECT name NAME, SUBSTR(jumin, 1, 6) 생년월일
FROM t_student
WHERE deptno1 = '101';

-- #4108
SELECT name NAME, SUBSTR(jumin, 1, 6) 생년월일
FROM t_student
WHERE SUBSTR(jumin, 1, 6) like '___8__';

SELECT * FROM t_student;
-- #4109
SELECT name NAME, jumin JUMIN
FROM t_student
WHERE grade = 4 AND jumin like '______2______';

-- -----------------------------------------------
-- INSTR()
-- 주어진 문자열이나 컬럼에서 특정 글자의 위치를 찾아주는 함수 (인덱스 리턴)
SELECT instr('ABCDEFG', 'D');
SELECT instr('ABCDEFG', 'EF'); -- 5;
SELECT instr('ABCDEFG', 'EFX'); -- 0 못 찾으면 0

-- #4110
SELECT name, tel, instr(tel, ')') 위치
FROM t_student WHERE deptno1 = '101';

-- #4111
SELECT name, tel, substr(tel, 1, instr(tel, ')') - 1)
FROM t_student
WHERE deptno1 = '101'

-- LPAD(), RPAD()

SELECT '1000', 1000;

SELECT LPAD('abcd', 10, '#'), RPAD('abcd', 10, '#');

-- t_student 테이블 : 1전공이 101번인 학생들의 id를 총 10자리로 출력하고
-- 왼쪽 빈자리는 ‘$’ 기호로 채우세요 / lpad() 사용
SELECT LPAD(id, 10, '$')
FROM t_student
WHERE deptno1 = '101';

-- LTRIM, RTRIM, TRIM
SELECT
    '     박한별     ',
    ltrim('     박한별     '),
    rtrim('     박한별     '),
    trim('     박한별     ')
;