-- 비등가 조인 (Non-Equi Join)

-- #6201)
-- t_customer 테이블, t_gift 테이블을 join 하여
-- 고객의 마일리지 포인트별로 받을수 있는 상품을 조회하여
-- 고객의 '이름(c_name)'과 포인트(c_point) 상품명(g_name)을 출력하세요
-- BETWEEN ~ AND ~ 사용

SELECT * FROM t_customer; -- 일단 함 보자
SELECT * FROM t_gift;

-- MySQL 구문
SELECT c.c_name 고객명, c.c_point 포인트, g.g_name 상품명
FROM t_customer c, t_gift g
WHERE c.c_point BETWEEN g.g_start AND g.g_end
;

-- ANSI 구문
SELECT c.c_name 고객명, c.c_point 포인트, g.g_name 상품명
FROM t_customer c JOIN t_gift g
    ON c.c_point BETWEEN g.g_start AND g.g_end
;

--  #6202) 연습
-- 앞 예제에서 조회한 상품의 이름(gname)과 필요수량이 몇개인지 조회하세요
-- (그룹함수 동원되어야 한다)

-- MySQL 구문
SELECT  g.g_name 상품명, count(*) "필요수량"
FROM t_customer c, t_gift g
WHERE c.c_point BETWEEN g.g_start AND g.g_end
GROUP BY g.g_name
;

-- ANSI 구문
SELECT g.g_name 상품명, count(*) "필요수량"
FROM t_customer c JOIN t_gift g
    ON c.c_point BETWEEN g.g_start AND g.g_end
GROUP BY g.g_name
;

-- #6203) 연습
-- t_student 테이블과 t_exam01 시험성적 테이블, t_credit 학점 테이블을 조회하여
-- 학생들의 이름과 점수와 학점을 출력하세요

SELECT * FROM t_exam01;  -- 일단 함 보자
SELECT * FROM t_credit;

-- MySQL    
SELECT s.name 학생이름, e.total 점수, cr.grade 학점
FROM t_student s, t_exam01 e, t_credit cr
WHERE s.studno = e.studno
    AND e.total BETWEEN cr.min_point AND cr.max_point
ORDER BY e.total DESC;

-- ANSI
SELECT s.name 학생이름, e.total 점수, cr.grade 학점
FROM t_student s JOIN t_exam01 e ON s.studno = e.studno
    JOIN t_credit cr ON e.total BETWEEN cr.min_point AND cr.max_point
ORDER BY e.total DESC;

-- -------------------------------------------------------
-- Outer Join
-- 지금까지의 JOIN 은 모두 INNER JOIN 이다.

SELECT s.name, p.name
FROM t_student s, t_professor p
WHERE s.profno  = p.PROFNO;

SELECT s.name, p.name
FROM t_student s JOIN t_professor p  -- 사실은 이게 INNER JOIN . (INNER 는 보통 생략함)
ON s.profno  = p.PROFNO;

SELECT s.name, p.name
FROM t_student s INNER JOIN t_professor p
ON s.profno  = p.PROFNO;

-- ---------------------------------
-- OUTER JOIN


-- #6206)
-- t_student 테이블과 t_professor 테이블 Join :
-- 학생이름과 지도교수 이름을 출력하세요.
-- 단! 지도교수가 결정되지 않은 학생의 명단도 함께 출력하세요

SELECT s.name, p.name
FROM t_student s LEFT OUTER JOIN t_professor p
ON s.profno  = p.PROFNO;

-- #6207)
-- t_student, t_professor 테이블 join :  
-- 학생이름과 지도교수 이름을 출력,
-- 단! 지도 학생이 결정되지 않은 교수 명단도 출력

SELECT s.name, p.name
FROM t_student s RIGHT OUTER JOIN t_professor p
ON s.profno  = p.PROFNO;

-- #6208)
-- t_student, t_professor 테이블 join :  
-- 학생이름과 지도교수 이름을 출력,
-- 단! 지도 학생이 결정되지 않은 교수 명단,
-- 지도교수가 결정되지 않은 학생명단 모두 출력

SELECT s.name, p.name
FROM t_student s FULL OUTER JOIN t_professor p -- MYSQL 은 FULL OUTER 지원하지 않는다
ON s.profno  = p.PROFNO;

-- 대신에 UNION 을 사용하여 full outer 구현 가능
SELECT s.name "학생이름", p.name "교수이름"
FROM t_student s LEFT JOIN t_professor p   -- ※MySQL 은 LEFT JOIN 이라 해도 된다
ON s.profno = p.profno
UNION
SELECT s.name "학생이름", p.name "교수이름"
FROM t_student s RIGHT JOIN t_professor p
ON s.profno = p.profno
;

SELECT * FROM t_dept2;

SELECT d1.dname, d2.dname
FROM t_dept2 d1, t_dept2 d2
WHERE d1.pdept = d2.dcode;