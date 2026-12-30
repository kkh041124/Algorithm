-- 코드를 입력하세요
SELECT COUNT(*) AS USERS
FROM USER_INFO
WHERE AGE BETWEEN 20 AND 29 AND YEAR(JOINED) = 2021



/*
조건 : 2021년에 가입한 회원 중 나이가 20세 이상 29세 이하인 회원
출력 : 회원이 몇 명인지
*/