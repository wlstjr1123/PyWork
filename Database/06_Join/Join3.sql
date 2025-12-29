-- MySQL 의 JOIN, <-- INNER JOIN

SELECT t_emp.deptno, t_emp.empno, t_emp.ename, t_dept.dname
FROM t_emp, t_dept
WHERE t_emp.deptno = t_dept.deptno;

-- 그동안 JOIN <=> INNER JOIN
SELECT t_emp.deptno, t_emp.empno, t_emp.ename, t_dept.dname
FROM t_emp INNER JOIN t_dept
ON t_emp.deptno = t_dept.deptno;

-- ---------------------------------------------------------
-- #08
-- NATURAL JOIN 은 두 테이블 간의 '동일한 이름'을 갖는 '모든 컬럼'들에 대해
-- EQUI JOIN 수행한다
-- NATURAL JOIN 이 수행되면, 추가로 USING 조건절, ON 조건절, WHERE 조건절에서
-- JOIN 조건을 정의할수 없다.
-- (** MS SQL Server 는 지원안함)


-- 사원 번호와 사원 이름， 소속부서 코드와 소속부서 이름을 찾아본다
-- #6301
-- t_emp, t_dept 테이블에서  
-- 사원번호, 사원이름，
-- 소속부서코드, 소속부서 이름 출력
-- 부서번호(deptno), 직원번호(empno) 오름차순 정렬
SELECT * FROM t_emp;
SELECT * FROM t_dept;

SELECT deptno, empno, ename, dname
FROM t_emp NATURAL JOIN t_dept
ORDER BY deptno, empno;

SELECT e.deptno, e.empno, e.ename, d.dname
FROM t_emp e, t_dept d
WHERE e.deptno = d.deptno
ORDER BY e.deptno, e.empno;

-- 아래 ’*’ 와일드카드처럼 별도의 칼럼 순서를 지정하지 않으면 NATURAL JOIN의 기준이 되는 칼럼 들이 다른 칼럼보다 먼저 출력된다.
-- (ex: DEPTNO가 첫 번째 칼럼이 된다.) 이때 NATURAL JOIN은 JOIN에 사용된 같은 이름의 칼럼을 '하나'로 처리한다

SELECT *
FROM t_emp NATURAL JOIN t_dept

SELECT *
FROM t_emp, t_dept