-- Desafio: WEATHER OBSERVATION STATION 5 (HACKERRANK)
-- Link: https://www.hackerrank.com/challenges/weather-observation-station-5/problem?isFullScreen=true
-- Objetivo: Descobrir o Nome da Cidade Mais Curta (Com Menos Letras)
--           Descobrir o Nome da Cidade Mais Longa (Com Mais Letras)

SELECT CITY, LENGTH(CITY)
FROM STATION
ORDER BY LENGTH(CITY) ASC, CITY ASC
LIMIT 1;

SELECT CITY, LENGTH(CITY)
FROM STATION
ORDER BY LENGTH(CITY) DESC, CITY ASC
LIMIT 1;