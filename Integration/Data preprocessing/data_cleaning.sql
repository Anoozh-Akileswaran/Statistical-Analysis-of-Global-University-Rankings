
UPDATE unesco SET country = 'United States'
WHERE country = 'United States of America';

DELETE FROM unesco WHERE
 unesco.country = 'Low income countries'
OR unesco.country = 'Lower middle income countries';


DELETE FROM unesco WHERE
unesco.country = 'North America and Western Europe'
OR unesco.country = 'East Asia and the Pacific'
OR unesco.country = 'Europe and Northern America'
OR unesco.country = 'Middle income countries'
OR unesco.country = 'American Samoa'
OR unesco.country = 'Small Island Developing States';


UPDATE unesco SET country = 'Russia'
WHERE country = 'Russian Federation';

UPDATE unesco SET country = 'United Kingdom'
WHERE country = 'United Kingdom of Great Britain and Northern Ireland';

UPDATE unesco SET country = 'Bolivia'
WHERE country = 'Bolivia (Plurinational State of)';

UPDATE unesco SET country = 'South Korea'
WHERE country = 'Republic of Korea';

UPDATE unesco SET country = 'Tanzania'
WHERE country = 'United Republic of Tanzania';

UPDATE unesco SET country = 'Venezuela'
WHERE country = 'Venezuela (Bolivarian Republic of)';


DELETE FROM "OECD" WHERE
 "OECD".country ='European Union (27 countries)';

DELETE FROM "OECD" WHERE
 "OECD".country ='G20';

DELETE FROM "OECD" WHERE
 "OECD".country ='G7';

DELETE FROM "OECD" WHERE
 "OECD".country ='European Union (27 countries)';

DELETE FROM "OECD" WHERE
 "OECD".country ='European Union';

UPDATE "OECD" SET country = 'China'
WHERE country = 'China (People''s Republic of)';

UPDATE "OECD" SET country = 'South Korea'
WHERE country = 'Korea';

UPDATE "OECD" SET country = 'Czech Republic'
WHERE country = 'Czechia';





UPDATE Countries SET countryname = 'Russia'
WHERE countryname = 'Russian Federation';

UPDATE Universities SET region = 'Russia'
WHERE region = 'Russian Federation';

UPDATE uniinfo SET location = 'Russia'
WHERE location = 'Russian Federation';



-------------------------
--

