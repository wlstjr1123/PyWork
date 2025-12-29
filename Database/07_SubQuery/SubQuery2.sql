-- 3. 다중칼럼 Sub Query
-- Sub Query 결과가 여러 칼럼인 경우.  
-- 주로 Primary Key 를 여러 칼럼을 합쳐서 만들었을 경우 한꺼번에
-- 비교하기 위해서 자주 사용.


-- #7201) 예제
-- t_student 테이블을 조회하여
-- 각 학년별로 최대 키를 가진 학생들의
-- 학년과 이름과 키를 출력하세요
-- 학년 오름차순으로 출력

-- 학년 별 최대키
SELECT grade, max(height) FROM t_student GROUP BY grade;

SELECT grade "학년", name "이름", height "키"
FROM t_student
WHERE (grade, height) IN (SELECT grade, max(height) FROM t_student GROUP BY grade)
ORDER BY 1 ASC
;

-- #7202) 연습
-- t_professor , t_department 테이블 :  
-- 각 학과별로 입사일이 가장 오래된 교수의
-- 교수번호와 이름, 입사일, 학과명을 출력하세요.  
-- 단 학과이름 순으로 오름차순 정렬하세요
SELECT * FROM t_professor;
SELECT * FROM t_department;

SELECT deptno, min(hiredate) FROM t_professor GROUP BY deptno;

SELECT p.profno '교수번호', p.name '교수명', p.hiredate '입사일', d.dname '학과명'
FROM t_professor p JOIN t_department d ON p.deptno = d.deptno
WHERE (p.deptno, p.hiredate) IN (SELECT deptno, min(hiredate) FROM t_professor GROUP BY deptno)
ORDER BY 학과명;

-- #7203) 연습
-- t_emp2 테이블 :
-- 직급별로 해당직급에서 최대 연봉을 받는 직원의
-- 이름과 직급, 연봉을 출력하세요,  
-- 단, 연봉순으로 오름차순 정렬하세요
SELECT * FROM t_emp2;

SELECT post, max(pay) FROM t_emp2 GROUP BY post;

SELECT name, post, pay
FROM t_emp2
WHERE (post, pay) IN (SELECT post, max(pay) 
                        FROM t_emp2 
                        GROUP BY post)
ORDER BY pay;

-- --------------------------------------------
-- 4. 상호연관 Sub Query
-- Main Query 값을 Sub Query 에 주고
-- Sub Query를 수행한 후 그 결과를 다시
-- Main Query 로 반환해서 수행하는 쿼리.
               
-- #7205) 연습
-- t_emp2 테이블 :  
-- 직원들 중에서 자신의 직급의 평균연봉과
-- 같거나 많이 받는 사람들의
-- 이름과 직급, 현재 연봉을 출력하세요.

SELECT a.name "사원이름", ifnull(a.post, '') "직급", a.pay "급여"
FROM t_emp2 a
WHERE a.pay >=  -- a 테이블 사원 의 직급의 평균 연봉
                (SELECT avg(b.pay) FROM t_emp2 b WHERE ifnull(a.post, '') = ifnull(b.post, ''))
;

-- 스칼라 서브 쿼리

SELECT
    (SELECT '박'),
    (SELECT '한'),
    (SELECT '??');

-- #7206) 예제
-- t_emp2, t_dept2 테이블:
-- 조회하여 사원들의 이름과 부서 이름을 출력

SELECT e.name, d.dname
FROM t_emp2 e, t_dept2 d
WHERE e.deptno = d.dcode
;

SELECT e.name '사원이름', (SELECT d.dname FROM t_dept2 d WHERE e.deptno = d.dcode) '부서이름'
FROM t_emp2 e;

-- ↑ JOIN 으로 작성한 쿼리와 같은 결과 나옴.  
-- 그러나 데이터 양이 적은 경우는 스칼라서브쿼리 방식이 Join 보다 낳은 성능을 보여줌

-- #7207) 예제
-- t_student, t_department 테이블 사용
-- 학생이름, 아이디, 학년, 제1전공 이름, 제2전공 이름이 나오게 하세요 (
-- 출력되게 하세요

SELECT * FROM t_student;
SELECT * FROM t_department;

SELECT 
    s.name name, 
    s.id id, 
    s.grade grade, 
    (SELECT d.dname FROM t_department d WHERE s.deptno1 = d.deptno) dname,
    IFNULL((SELECT d.dname FROM t_department d WHERE s.deptno2 = d.deptno), '') dname2
FROM t_student s
;

SELECT s.name, s.id, s.grade, d.dname, ifnull(d2.dname, '')
FROM t_student s JOIN t_department d ON s.deptno1 = d.deptno
    LEFT JOIN t_department d2 ON deptno2 = d2.deptno;