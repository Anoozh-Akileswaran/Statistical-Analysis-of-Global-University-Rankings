DROP TABLE IF EXISTS additional_information, ranked_at_part_1, ranked_at_part_2, "additional_information_theWorldUniversities",
grant_to, located_in;
CREATE TABLE additional_information(

    -----------------
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    score TEXT,
    -------------
    rank TEXT,
    region_rank Text,
    ----------------
    region TEXT,
    ---------------
    code TEXT,
    logo TEXT,
---------------------------
 Indicator_PCP TEXT,
    Indicator_Award TEXT,
    Indicator_HICI TEXT,
    Indicator_Pub TEXT,
    Indicator_NS Text,
    Indicator_Alumni TEXT,

    PRIMARY KEY (name, Time, Ranking_Type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES academic_ranking(name, time, ranking_type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES rankingtable(name, Time, Ranking_Type),
    FOREIGN KEY (name) REFERENCES region(name),
    FOREIGN KEY (name) REFERENCES symbols(name),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES scoretable(name, Time, Ranking_Type)

);

INSERT INTO additional_information
SELECT academic_ranking.name, academic_ranking.Time, academic_ranking.Ranking_Type, score, rank, region_rank, region.region, code, logo,
       Indicator_PCP, Indicator_Award, Indicator_HICI,Indicator_Pub, Indicator_NS, Indicator_Alumni
FROM scoretable, rankingtable, region, symbols, academic_ranking
WHERE scoretable.name = rankingtable.name and
    scoretable.Time = rankingtable.Time and
    scoretable.ranking_type = rankingtable.ranking_type and
    scoretable.name = academic_ranking.name and
    scoretable.Time = academic_ranking.Time and
    scoretable.ranking_type = academic_ranking.ranking_type
    and scoretable.name = region.name and
    scoretable.name = symbols.name;
-------------------------------------
CREATE TABLE ranked_at_part_1(
    name TEXT,
    university_name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    Indicator_PCP TEXT,
    Indicator_Award TEXT,
    Indicator_HICI TEXT,
    Indicator_Pub TEXT,
    Indicator_NS Text,
    Indicator_Alumni TEXT,
    region TEXT,

    PRIMARY KEY (name, Time, Ranking_Type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES academic_ranking(name, time, ranking_type),
    FOREIGN KEY (name, Ranking_Type) REFERENCES universities(name, Ranking_Type)

);

INSERT INTO ranked_at_part_1
SELECT
    academic_ranking.name,
    universities.name,
    Time,
    academic_ranking.ranking_Type,
    Indicator_PCP,
    Indicator_Award,
    Indicator_HICI,
    Indicator_Pub,
    Indicator_NS,
    Indicator_Alumni,
    universities.region
FROM academic_ranking,  universities
where academic_ranking.name = universities.name and
      academic_ranking.ranking_type = universities.ranking_type;
-------------------------------------
CREATE TABLE ranked_at_part_2(
    name TEXT,
    university_name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_research TEXT,
    scores_teaching TEXT,
    scores_industry_income TEXT,
    scores_international_outlook TEXT,
    scores_citations TEXT,
    PRIMARY KEY (name, Time, Ranking_Type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES the_world_university_ranking(name, time, ranking_type) ,
    FOREIGN KEY (university_name, Ranking_Type) REFERENCES universities(name, ranking_type)

);

INSERT INTO ranked_at_part_2
SELECT
    the_world_university_ranking.name,
    universities.name,
    Time,
    the_world_university_ranking.Ranking_Type,
    scores_research,
    scores_teaching,
    scores_industry_income,
    scores_international_outlook,
    scores_citations
FROM the_world_university_ranking,  universities
where the_world_university_ranking.name = universities.name
and the_world_university_ranking.ranking_type = universities.ranking_type;

-----------------------------------------
CREATE TABLE "additional_information_theWorldUniversities"(
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_research TEXT,
    scores_teaching TEXT,
    scores_industry_income TEXT,
    scores_international_outlook TEXT,
    scores_citations TEXT,
    ------------------------------
    scores_overall TEXT,
    ----------------------
    rank TEXT,
    scores_overall_rank INTEGER,
    ------------------------
     scores_research_rank INTEGER,
    -----------------------------
    scores_teaching_rank INTEGER,
    ----------------------------
    scores_industry_income_rank INTEGER,
    ------------------------
    scores_international_outlook_rank INTEGER,
    ---------------------------
    scores_citations_rank INTEGER,
    ---------------------------
    uncredited BOOLEAN,
    closed BOOLEAN,
    aliases Text,
    location TEXT,
    PRIMARY KEY(name, Time, ranking_Type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES
      the_world_university_ranking(name, time, ranking_type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES scores(name, time, RANKING_TYPE),
    FOREIGN KEY (name,Time,Ranking_Type) REFERENCES  researchrank(name, time, ranking_type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES teachingrank(name, time, ranking_type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES industry_income_rank(name, time, ranking_type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES international_outlook_rank(name, time, ranking_type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES citations_rank(name, time, ranking_type),
    FOREIGN KEY (name, Time, Ranking_Type) REFERENCES uniinfo(name, time, ranking_type)

);

INSERT INTO "additional_information_theWorldUniversities"
SELECT
    the_world_university_ranking.name,
    the_world_university_ranking.Time,
    the_world_university_ranking.Ranking_Type,
    scores_research,
    scores_teaching,
    scores_industry_income,
    scores_international_outlook,
    scores_citations,
    scores_overall,
    rank,
    scores_overall_rank,
    scores_research_rank,
    scores_teaching_rank,
    scores_industry_income_rank,
    scores_international_outlook_rank,
    scores_citations_rank,
    uncredited,
    closed,
    aliases,
    location
FROM the_world_university_ranking,scores, researchrank, teachingrank, industry_income_rank, international_outlook_rank, citations_rank, uniinfo, rank
WHERE the_world_university_ranking.name = researchrank.name and
      the_world_university_ranking.name = teachingrank.name and
      the_world_university_ranking.name = industry_income_rank.name and
      the_world_university_ranking.name = scores.name and
      the_world_university_ranking.name = international_outlook_rank.name and
      the_world_university_ranking.name = citations_rank.name and
      the_world_university_ranking.name = uniinfo.name and
      the_world_university_ranking.name = rank.name and

      the_world_university_ranking.Time = researchrank.Time and
      the_world_university_ranking.Time = teachingrank.Time and
      the_world_university_ranking.Time = industry_income_rank.Time and
       the_world_university_ranking.time = scores.time and
      the_world_university_ranking.Time = international_outlook_rank.Time and
      the_world_university_ranking.Time = citations_rank.Time and
      the_world_university_ranking.Time = uniinfo.Time and
      the_world_university_ranking.Time = rank.Time and

      the_world_university_ranking.ranking_type = researchrank.ranking_type and
      the_world_university_ranking.ranking_type = teachingrank.ranking_type and
      the_world_university_ranking.ranking_type = industry_income_rank.ranking_type and
       the_world_university_ranking.ranking_type = scores.ranking_type and
      the_world_university_ranking.ranking_type = international_outlook_rank.ranking_type and
      the_world_university_ranking.ranking_type = citations_rank.ranking_type and
      the_world_university_ranking.ranking_type = uniinfo.ranking_type and
      the_world_university_ranking.ranking_type = rank.ranking_type;


CREATE TABLE grant_to(
    name TEXT,
    Region TEXT,
    Ranking_type Text,
    GrantNumber TEXT unique,
    GrantType VARCHAR(255),
    FirstName VARCHAR(255),
    MiddleName VARCHAR(255),
    LastName VARCHAR(255),
    Institution VARCHAR(255),
    City VARCHAR(255),
    State VARCHAR(255),
    PostalCode VARCHAR(20),
    Country VARCHAR(255),
    CommissionDate DATE,
    YearAwarded TEXT,
    ProjectTitle VARCHAR(255),
    Program VARCHAR(255),
    Division VARCHAR(255),
    GrantAmountApproved money,
    FinalGrantAward money,
    GrantStartDate DATE,
    GrantEndDate DATE,
    ProjectDescription TEXT,
    PRIMARY KEY (name, Ranking_type, GrantNumber),
    FOREIGN KEY(name, Ranking_type) REFERENCES universities(name, ranking_type),
    FOREIGN KEY( GrantNumber) REFERENCES us_national_grants(grantnumber)

);

INSERT INTO grant_to
SELECT name, region, ranking_type,GrantNumber,
    GrantType,
    FirstName,
    MiddleName,
    LastName,
    Institution,
    City,
    State,
    PostalCode,
    Country,
    CommissionDate,
    YearAwarded,
    ProjectTitle,
    Program,
    Division,
    GrantAmountApproved,
    FinalGrantAward,
    GrantStartDate,
    GrantEndDate,
    ProjectDescription
FROM us_national_grants, universities
WHERE us_national_grants.institution = universities.name
  ON CONFLICT (grantnumber) DO NOTHING;;

--------------------------------------------

CREATE TABLE  located_in(
    name TEXT,
    Region TEXT,
    Ranking_type TEXT,
    countryName TEXT,
    PRIMARY KEY (name, Ranking_type),
    FOREIGN KEY (name, Ranking_type) REFERENCES universities(name, ranking_type),
    FOREIGN KEY (countryName) REFERENCES countries(countryname)
);


INSERT INTO located_in
SELECT name, region, ranking_type,countries.countryname
FROM universities, countries
where universities.region= countries.countryname ;







