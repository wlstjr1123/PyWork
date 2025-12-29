-- 복합키 제약조건 만들기

CREATE TABLE test_member (
    mb_uid INT NOT NULL,
    mb_nick VARCHAR(10) NOT NULL,
    mb_name VARCHAR(10) NOT NULL,

    CONSTRAINT test_member_pk PRIMARY KEY(mb_uid, mb_nick) -- 두개 컬럼의 조합을 복합키 설정
);

INSERT INTO test_member VALUES(1, 'aaa', 'John');

INSERT INTO test_member VALUES(1, 'bbb', 'John');

INSERT INTO test_member VALUES(2, 'aaa', 'John');

INSERT INTO test_member(mb_Uid) VALUE(1);