SELECT academic_ranking.name

From academic_ranking, region, rankingtable
where academic_ranking.name = region.name AND
      academic_ranking.name = rankingtable.name AND
      academic_ranking.time = rankingtable.time AND
      academic_ranking.ranking_type = rankingtable.ranking_type AND
      academic_ranking.region = region.region AND
      academic_ranking.time = 2024;

SELECT *
   From unesco
   WHERE unesco.indicator = 'Gross enrolment ratio, primary to tertiary, both sexes (%)';

SELECT the_world_university_ranking.name, the_world_university_ranking.time, the_world_university_ranking.ranking_type,
       uniinfo.location, scores.scores_overall, rank.rank

FROM the_world_university_ranking, scores, rank, uniinfo

WHERE the_world_university_ranking.name =  scores.name AND
      the_world_university_ranking.name = rank.name AND
      the_world_university_ranking.time = rank.time AND
      the_world_university_ranking.time = scores.time AND
      the_world_university_ranking.name = uniinfo.name AND
      the_world_university_ranking.time = uniinfo.time AND
      the_world_university_ranking.time = 2024;


SELECT unesco.Time, unesco.country, unesco.value, unesco.Indicator
From unesco
WHERE country = 'Bolivia (Plurinational State of)';


-----------------------------------------------
SELECT * FROM subject_offered ;

SELECT  distinct rankingtable.time, rankingtable.name, rankingtable.rank
FROM rankingtable
WHERE
      rankingtable.name = 'Yale University'
order by rank;




SELECT  grant_to.name, finalgrantaward ,rankingtable.rank, rankingtable.time
FROM grant_to, rankingtable
WHERE grant_to.name = rankingtable.name AND
      cast(grant_to.yearawarded AS INT) =  rankingtable.time
order by rank;


SELECT grant_to.name,grant_to.ranking_type, count(grant_to.name), sum(grant_to.finalgrantaward)as sum
FROM grant_to
group by grant_to.name, grant_to.ranking_type
order by sum DESC;











SELECT  the_world_university_ranking.name, the_world_university_ranking.time, the_world_university_ranking.ranking_type,
       uniinfo.location, rank.rank
FROM the_world_university_ranking, scores, rank, uniinfo, academic_ranking
WHERE (the_world_university_ranking.name =  scores.name AND
      the_world_university_ranking.name = rank.name AND
      the_world_university_ranking.time = rank.time AND
      the_world_university_ranking.time = scores.time AND
      the_world_university_ranking.name = uniinfo.name AND
      the_world_university_ranking.time = uniinfo.time AND
      the_world_university_ranking.name IN
      (SELECT grant_to.name
        FROM grant_to
        WHERE the_world_university_ranking.ranking_type = grant_to.ranking_type OR
              academic_ranking.ranking_type = grant_to.ranking_type
        group by grant_to.name, grant_to.ranking_type
        order by sum(grant_to.finalgrantaward) DESC
        LIMIT 30))
;


SELECT * From academic_ranking
WHERE name = 'Test University'



;
SELECT distinct academic_ranking.name, academic_ranking.Time, academic_ranking.ranking_type,
       region.region, rankingtable.rank
FROM academic_ranking, region, rankingtable, the_world_university_ranking
WHERE (academic_ranking.name = region.name AND
      academic_ranking.name = rankingtable.name AND
      academic_ranking.time = rankingtable.time AND
      academic_ranking.ranking_type = rankingtable.ranking_type AND
      academic_ranking.region = region.region AND
       academic_ranking.time = 2015 AND
      academic_ranking.name IN
      (SELECT grant_to.name
        FROM grant_to
        WHERE (the_world_university_ranking.ranking_type = grant_to.ranking_type OR
              academic_ranking.ranking_type = grant_to.ranking_type) AND
            grant_to.yearawarded = '2015'
        group by grant_to.name, grant_to.ranking_type
        order by sum(grant_to.finalgrantaward) DESC
        ));


SELECT additional_information.region, count(additional_information.region)
From additional_information
GROUP BY additional_information.region;

SELECT * from "OECD"
where "OECD".indicator = 'Spending on tertiary education';

SELECT unesco.Time, unesco.country, unesco.value, unesco.Indicator
From unesco
WHERE indicator = 'Government expenditure on tertiary education, US$ (millions)'
AND country = 'United States of America'
AND time = 2020
;

SELECT  country  FROM "OECD"
WHERE country = 'Czechia';
--CHANGE THE UNITED KINGDOM COUNTRY NAME!!!!!!
SELECT  unesco.Time, unesco.country, unesco.value, unesco.Indicator  FROM unesco
WHERE country = 'Russia';


SELECT * FROM "OECD"
WHERE "OECD".indicator = 'Population'
AND "OECD".subject = 'Total'
AND "OECD".country = 'Russia';

SELECT "OECD".country, "OECD".time_period, "OBS_VALUE","OECD".indicator, measure FROM "OECD"
WHERE "OECD".indicator = 'Gross domestic product (GDP)'
AND "OECD".subject = 'Total'
AND "OECD".measure ='Million US dollars'
limit 1000;



SELECT * FROM "OECD"
WHERE "OECD".indicator = 'Inflation (CPI)'
AND "OECD".subject = 'Total'
AND "OECD".frequency = 'Annual'
AND "OECD".measure = 'Annual growth rate (%)'
AND time_period = '2020';

SELECT * FROM "additional_information_theWorldUniversities"
WHERE location = 'Iran';

SELECT * from the_world_university_ranking;

SELECT "OECD".country, "OECD".time_period, "OBS_VALUE","OECD".indicator FROM "OECD"
WHERE "OECD".indicator = 'Taxes'
AND "OECD".subject = 'Total'
AND "OECD".frequency = 'Annual';

SELECT  *FROM unesco;

SELECT "OECD".country, "OECD".time_period, "OBS_VALUE","OECD".indicator FROM "OECD"
                    WHERE "OECD".indicator = 'Inflation (CPI)'
                    AND "OECD".subject = 'Total'
                    AND "OECD".measure = 'Annual growth rate (%)'
                    AND "OECD".frequency = 'Annual'
                    AND "OECD".country = 'Switzerland'
                    AND "OECD".time_period = '2014';



------------------------------ Acadmic Ranking Location is filled with wrong countries
SELECT * FROM region WHERE region ='United Arab Emirates';

UPDATE region set region = 'test'
where region = 'region';
SELECT * FROM "additional_information_theWorldUniversities" WHERE
location = 'Russian Federation'
