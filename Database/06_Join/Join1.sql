-- Join
-- FROM 절의 테이블에도 별명(alias) 를 줄수 있다.

-- 20 rows
SELECT s.studno, s.name, s.deptno1
FROM t_student s;
-- 이 경우 s. 을 안붙여도 된다. <- 어차피 FROM 의 테이블은 한개뿐이니까.

-- 12 rows
SELECT d.deptno, d.dname
FROM t_department d;

-- 카티션곱 (Carttesion Product)
-- 두개의 테이블을 JOIN 하게 되면,
-- 각 테이블의 레코드들의 모든 조합이 출력된다.
-- WHERE 나 ON 등으로 JOIN 조건이 주어지지 않으면
-- 모든 카티션곱이 출력된다.

-- 240 rows <= 20 rows * 12 rows
SELECT *
FROM t_student s, t_department d -- <- 여러 table을 join
;

SELECT *
FROM t_student CROSS JOIN t_department
;

SELECT s.studno, s.name, s.deptno1, d.deptno, d.dname
FROM t_student s, t_department d
;

-- 위 카티션 곱에서 join 조건을 주면 원하는 row 만 SELECT 가능.

-- ---------------------------------------------------------------------------------
-- Equi Join (등가 Join)
-- 일반적으로 많이 쓰이는 Join 이며, 양쪽 테이블 Join 한 카티션곱에서 ‘같은조건’이 존재할 경우만 값을 가져오는 것

-- 예) #6101
-- t_student 테이블과 t_department 테이블을 사용하여 학생이름, 1전공 학과번호, 1전공 학과 이름을 출력하세요

-- MySQL 구문
SELECT s.name, s.deptno1, d.dname
FROM t_student s, t_department d
WHERE s.deptno1 = d.deptno -- Join 조건
;

-- ANSI SQL 구문 (표준 SQL)
SELECT s.name, s.deptno1, d.dname
FROM t_student s JOIN t_department d ON s.deptno1 = d.deptno
;

-- 제 2전공은?
-- MySQL 구문
-- null 값은 아래 JOIN 조건에 참여 안함
SELECT s.name, s.deptno2 제2학과번호, d.dname 제2학과이름
FROM t_student s, t_department d
WHERE s.deptno2 = d.deptno
;

SELECT * FROM t_student;
SELECT * FROM t_professor;

-- 연습 #6102)
-- t_student 테이블, t_professor 테이블 을 join하여
-- ‘학생이름’, ‘지도교수번호’, ‘지도교수이름’ 을 출력하세요

-- MySQL 구문
SELECT s.name, s.profno, p.name
FROM t_student s, t_professor p
WHERE s.profno = p.profno
ORDER BY s.profno;
-- ANSI
SELECT s.name, s.profno, p.name
FROM t_student s JOIN t_professor p ON s.profno = p.profno
ORDER BY s.profno;

-- 3테이블 JOIN

-- #6103
-- t_student, t_department, t_professor 테이블 을 join 하여
--  학생의 이름, 1학과이름, 지도교수 이름  을 출력하세요

-- 3개 테이블 join  MySQL 구문
SELECT s.name, d.dname, p.name
FROM t_student s, t_department d, t_professor p
WHERE s.deptno1 = d.deptno AND s.profno = p.profno
;

-- ANSI 구문
SELECT s.name, d.dname, p.name
FROM
    t_student s
        JOIN t_department d ON s.deptno1 = d.deptno
        JOIN t_professor p ON s.profno = p.profno
;

-- 연습 #6104
-- t_emp2 테이블과 t_post 테이블을 조회하여
-- 사원의 이름과 직급, 현재연봉,
-- 해당직급의 연봉의 하한금액(s_pay)과
-- 상한금액(e_pay)을 출력하세요


select * from t_emp2;   -- 일단 함 보자
select * from t_post;

-- MySQL
SELECT e.name, e.post, e.pay, p.s_pay, p.e_pay
FROM t_emp2 e, t_post p
WHERE e.post = p.post
;

-- ANSI
SELECT e.name, e.post, e.pay, p.s_pay, p.e_pay
FROM t_emp2 e JOIN t_post p ON e.post = p.post

-- #6105
    -- 단! 위 join 조건 보다 검색조건을 먼저 수행하게 된다.
    -- 일반적으로 DB 내부에선 JOIN 조건보다 검색조건을 먼저 수행 -> 카티션곱 부하를 줄이기 위해

