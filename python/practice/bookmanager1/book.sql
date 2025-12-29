-- 동작에 필요한 쿼리문들을 작성해보세요
CREATE TABLE IF NOT EXISTS exam_book (
    no VARCHAR(5) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    price INT DEFAULT 0 CHECK(price >= 0),
    publishedAt DATE NOT NULL
);

INSERT INTO exam_book VALUES ('A0001', 'Python', 10000, '2019-01-01');

SELECT * FROM exam_book WHERE no = 'A0001';

SELECT * FROM exam_book;

SELECT * FROM exam_book ORDER BY no DESC;

SELECT max(LENGTH(no)) as no, max(LENGTH(title)) as title, max(LENGTH(price)) as price, max(LENGTH(publishedAt)) as publishedAt FROM exam_book;

DROP TABLE IF EXISTS exam_book;