-- Desafio: HIGHER THAN 75 (HACKERRANK)
-- Link: https://www.hackerrank.com/challenges/earnings-of-employees/problem?isFullScreen=true
-- Objetivo: Descobrir o Valor de Ganhos Totais que alguém recebeu E Descobrir quantas pessoas ganharam isto.

SELECT (salary * months) AS earnings, COUNT(*)
FROM Employee
GROUP BY earnings --Podemos usar também: GROUP BY (salary * months), porém no MySQL ele aceita Apelidos
ORDER BY earnings DESC
LIMIT 1;