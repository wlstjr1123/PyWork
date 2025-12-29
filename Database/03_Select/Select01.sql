SELECT * FROM t_emp;

SELECT empno, ENAME, ENAME, ENAME
FROM t_emp;

SELECT studno 학번, name 이름
FROM t_student;

SELECT studno "학번 학번", name AS 이름, jumin `주민번호`
FROM t_student;

-- 연습1
-- t_emp 테이블에서  empno 를 '사원번호',
-- ename을 '사원명',
-- job을 '직업'으로 별명을 설정하여 출력
SELECT empno as 사원번호, ENAME as '사원명', JOB as '직업'
FROM t_emp;





-- t_dept 테이블을 사용하여 deptno를 '부서#', dname을 '부서명', loc를 '위치' 로 별명을 설정하여 출력
SELECT DEPTNO `부서#`, DNAME as '부서명', loc as '위치'
FROM t_dept;

-- DISTINCT - 중복값 제거하고 출력
-- SELECT  DISTINCT [컬럼명 또는 표현식] FROM [테이블명, 뷰명] ;
SELECT distinct deptno FROM t_emp;

-- DISTINCT 연습
-- 학생테이블(t_student) 에서
-- 제1전공 (deptno1) 을 중복값을 제거하여 출력해보기
SELECT distinct deptno1
FROM t_student;

SELECT 'aaa', 'bbb', name FROM t_professor;

-- MySQL 에서 문자열 연결
SELECT 'aaa' + 'bbb'; -- 0
SELECT concat('aaa', 'bbb');

SELECT name, position FROM t_professor;
SELECT concat(name, '-', position) AS 교수님목록 FROM t_professor;