-- ROUND(), TRUNCATE(), CEIL(), FLOOR()

SELECT
    '12.5'
    ,ROUND(12.5)
    ,TRUNCATE(12.5, 0)
    ,CEIL(12.5)
    ,FLOOR(12.5);


-- MOD() : 나머지 연산
-- POWER() 제곱

SELECT MOD(12, 10)
    , POWER(3, 2)
    , POWER(2, 1/2)
--    ,POWER(-1, 1/2) -- 허수 계산 안됨
;