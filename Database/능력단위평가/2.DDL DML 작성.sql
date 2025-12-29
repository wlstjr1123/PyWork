-- ──────────────────────────────────────────────────────────
-- ↓ DDL 작성하기
-- 🟦☞

CREATE TABLE test_department(
    dept_uid INT PRIMARY KEY,
    dept_name VARCHAR(30) NOT NULL UNIQUE,
    dept_build VARCHAR(4) CHECK(dept_build IN ('K301', 'A203', 'B306'))
);
CREATE TABLE test_student(
    stu_uid INT PRIMARY KEY,
    stu_name VARCHAR(20) NOT NULL,
    stu_age INT CHECK(stu_age > 0),
    stu_grade INT CHECK(stu_grade >= 1 AND stu_grade <= 4),
    dept_uid INT,
    FOREIGN KEY (dept_uid) REFERENCES test_department(dept_uid)
);
-- ↓ DML 작성하기
-- 🟦☞
INSERT INTO test_department (dept_uid, dept_name, dept_build)
    VALUES
        (1000, "정보통신과", 'K301')
        ,(1001, "영상정보공학과", 'A203')
        ,(1002, "컴퓨터공학과", 'B306');

INSERT INTO test_student (stu_uid, stu_name, stu_age, stu_grade, dept_uid)
    VALUES
        (101, "고길동", 20, 1, 1000)
        ,(102, "또치", 21, 2, 1001)
        ,(103, "둘리", 22, 3, 1002)
        ,(104, "홍길동", 23, 4, 1000)
        ,(105, "이윤나", 21, 2, 1001);

SELECT * FROM test_department;
SELECT * FROM test_student;