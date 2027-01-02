-- 코드를 작성해주세요
SELECT ID, FISH_NAME, LENGTH
FROM FISH_INFO I
JOIN FISH_NAME_INFO N
ON I.FISH_TYPE = N.FISH_TYPE
WHERE (I.FISH_TYPE, LENGTH) IN (SELECT F.FISH_TYPE, MAX(LENGTH) FROM FISH_INFO F GROUP BY F.FISH_TYPE)

/*
출력 : 물고기의 ID 컬럼명은 ID, 이름 컬럼명은 FISH_NAME, 길이 컬럼명은 LENGTH
조건 : 물고기 종류 별
정렬 : 물고기의 ID에 대해 오름차순 

## 종류별 최댓값을 가진 줄 찾기

**문제:** 물고기 종류별로 가장 큰 물고기의 ID, 이름, 길이 출력

### 핵심
`GROUP BY + MAX`는 **최댓값만** 알려주고, 그게 **어느 줄인지(ID)는** 알려주지 않는다. 그래서 두 단계로 나눈다.

1. **안쪽 쿼리:** 종류별 최댓값 기준표 만들기
2. **바깥 쿼리:** (종류, 값)이 기준표와 일치하는 줄 찾기

### 내가 완성한 쿼리
```sql
SELECT ID, FISH_NAME, LENGTH
FROM FISH_INFO I
JOIN FISH_NAME_INFO N
    ON I.FISH_TYPE = N.FISH_TYPE
WHERE (I.FISH_TYPE, LENGTH) IN (
    SELECT F.FISH_TYPE, MAX(LENGTH)
    FROM FISH_INFO F
    GROUP BY F.FISH_TYPE
)
ORDER BY ID;
```

### 내가 틀렸던 것

| 실수 | 왜 틀렸나 | 바른 방법 |
|---|---|---|
| `CHOOSE(...)` | MySQL에 없는 함수 | 이름 테이블을 JOIN |
| `HAVING MAX(LENGTH)` | 비교가 없어서 0이나 NULL만 아니면 통과 | 비교 대상을 꼭 쓰기 |
| `SELECT ID, MAX(LENGTH)` + `GROUP BY FISH_NAME` | 에러가 나거나 엉뚱한 ID가 붙음 | 서브쿼리로 두 단계 |

### 서브쿼리 비교법

| 서브쿼리의 답 | 비교 |
|---|---|
| 값 하나 | `=`, `>`, `<` |
| 값 여러 개 | `IN` |
| 짝 여러 개 | `(A, B) IN` |

### 주의
- 길이만 비교하면 안 된다. 다른 종류가 우연히 같은 길이일 수 있어서 **종류도 함께** 비교한다.
- 최댓값이 같은 줄이 둘이면 **둘 다** 나온다.

### 문제 읽을 때 체크 순서
1. 어떤 줄만 남기나? → `WHERE`
2. 다른 테이블의 정보를 덧붙이나? → `JOIN`
3. 같은 종류의 목록 두 개를 합치나? → `UNION ALL`
4. "~별" 계산이 있나? → `GROUP BY`
5. 계산한 결과로 거르나? → `HAVING`
6. **"~별 최대/최소인 것의 전체 정보"인가?** → `GROUP BY` 서브쿼리 + `IN`
7. 정렬 조건을 빠뜨리지 않았나? → `ORDER BY`
*/