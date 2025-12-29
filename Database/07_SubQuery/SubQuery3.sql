-- INSERT
-- UPDATE 의 SET 절
-- DELETE 의 FROM 절
-- CREATE TABLe

-- ↑ 역서도 서브쿼리 사용 가능.
CREATE TABLE test_emp_a (
   emp_id    INT,
   emp_name  VARCHAR(100)
);
CREATE TABLE test_emp_b (
   emp_id    INT,
   emp_name  VARCHAR(100)
);

-- 한 row 씩 INSERT

INSERT INTO test_emp_a VALUES(101, '아이언맨');

INSERt INTO test_emp_b VALUES(201, '박한별')

-- 여러개 row(들)을 한번에 INSERT
SELECT * FROM test_emp_a;
SELECT * FROM test_emp_b;

INSERT INTO test_emp_a
VALUES (102, '모카'), (103, '두부'), (104, '로켓');


SELECT * FROM test_emp_a WHERE emp_id = 102;

INSERT INTO test_emp_a
    (SELECT * FROM test_emp_a WHERE emp_id = 102)

-- row 들을 두배로 뻥튀기
INSERT INTO test_emp_a (SELECT * FROM test_emp_a);

INSERT INTO test_emp_b(emp_name)
    SELECT CONCAT(emp_name, '씨') FROM test_emp_a;

SELECT * FROM test_emp_b;

CREATE TABLE test_emp_c
AS
SELECT * FROM test_emp_a;

SELECt * FROM test_emp_c;