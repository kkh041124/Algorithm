-- 코드를 입력하세요
SELECT COUNT(DISTINCT NAME)
FROM ANIMAL_INS

/*
조건 : 이름이 NULL인 경우는 집계하지 않으며 중복되는 이름은 하나
출력 : 동물 보호소에 들어온 동물의 이름은 몇 개
*/