-- 코드를 작성해주세요
SELECT SUM(PRICE) AS TOTAL_PRICE
FROM ITEM_INFO
WHERE RARITY = "LEGEND"

/*
조건 : 희귀도가 'LEGEND'인 아이템
출력 : 가격의 총합 => TOTAL_PRICE
*/