-- 데이터 다루기 위한 필요한 쿼리 테스트

-- 테이블 생성 DDL
CREATE TABLE IF NOt EXISTS exam_inventory (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(200) NOT NULL,
    price INT NOT NULL CHECK(price > 0),
    stock INT DEFAULT 0,
    regDate DATETIME DEFAULT now()
)

-- 목록
SELECt * FROM exam_inventory ORDER BY id;

-- 특정 id 의 row
SELECt * FROM exam_inventory WHERE id = 1 ORDER BY id;

-- INSERT
INSERT INTO exam_inventory(name, price, stock) VALUES ('모카', 10000, 10);

-- UPDATE
UPDATE exam_inventory SET name = '로켓', price = 20000, stock = 20 WHERE id = 1;

-- DELETE
DELETE FROM exam_inventory WHERE id = 1;