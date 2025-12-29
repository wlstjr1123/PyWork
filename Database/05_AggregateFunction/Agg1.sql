SELECT COUNT(*), count(name), count(HPAGE) FROM t_professor; -- 그룹함수에서 집계할때 null 값은 배제된다

SELECT * FROM t_professor;

-- bouns 가 null 이 아닌 교수님들의 집계결과.
SELECT count(bonus), sum(bonus), avg(bonus), max(bonus), min(bonus) FROM t_professor;

-- --------------------------------------------------------------------

-- 교수님들의 보너스 평균값 출력 ( AVG() 사용)
-- 그룹함수는 null 값은 계산안하기 때문에
-- null 허용 필드에 대해 계산할때는 반드시 ifnull 등을 사용하여 처리해야 함

SELECT avg(bonus), avg(ifnull(bonus, 0)) FROM t_professor;

-- GROUP BY 의 예

-- t_professor 테이블에서 '학과별'로 교수들의 평균 급여를 출력하세요
SELECT deptno, avg(pay) FROM t_professor; -- 에러

-- SELECT 절에 그룹함수 아닌 것과 그룹함수는 같이 올수는 없다.  이 경우 그룹함수가 아닌 것들은 GROUP BY 로 묶여야 할 것이다.
SELECT deptno, avg(pay), round(avg(ifnull(bonus, 0)), 1) FROM t_professor
GROUP BY deptno;

-- #5101
SELECT deptno, position, avg(pay) 평균급여 FROM t_professor
GROUP BY deptno, position
ORDER BY deptno ASC, position DESC;

-- 학과별 평균급여를 출력하되, 평균급여가 300 보다 많은 학과만 출력
SELECT deptno, avg(pay) 평균급여 FROM t_professor
-- WHERE avg(pay) > 300 -- 그룹 함수는 where 절에서 사용 불가
GROUP BY deptno;

-- HAVING 절: 구룹함수에 대한 조건절
SELECT deptno, avg(pay) 평균급여 FROM t_professor
GROUP BY deptno
HAVING avg(pay) > 300;

-- <SELECT 쿼리문 순서>  - 처리 순서
-- SELECT               - (5)
-- FROM                 - (1)
-- WHERE                - (2)
-- GROUP BY             - (3)
-- HAVING               - (4)
-- ORDER BY             - (6)

SELECT deptno 학과, avg(pay) 평균급여 FROM t_professor
# WHERE 학과 > 100 -- WHERE 절에선 컬럼 별명 사용 불가!
GROUP BY deptno
-- HAVING avg(pay) > 300
HAVING  평균급여 > 300
ORDER BY
    avg(pay) DESC
    -- 평균급여 DESC; -- ORDER BY 절에서는 커럼별명 사용 가능
    -- 2 DESC;
;
