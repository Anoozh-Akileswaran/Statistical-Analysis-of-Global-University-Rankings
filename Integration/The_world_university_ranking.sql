
DROP TABLE if exists The_World_University_Ranking, scores, citations_rank, countries,
    industry_income_rank, international_outlook_rank, rank, ResearchRank, student_information, subject_offered, TeachingRank,
    The_World_University_Ranking, uniinfo, Universities CASCADE ;
DROP INDEX IF EXISTS index_theWorldUniversityRanking;

CREATE TABLE The_World_University_Ranking (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_research TEXT,
    scores_teaching TEXT,
    scores_industry_income TEXT,
    scores_international_outlook TEXT,
    scores_citations TEXT,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE Scores (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_overall TEXT,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE Rank (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    rank TEXT,
    scores_overall_rank INTEGER,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE uniinfo (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    uncredited BOOLEAN,
    closed BOOLEAN,
    aliases Text,
    location TEXT,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE ResearchRank (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_research_rank INTEGER,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE TeachingRank (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_teaching_rank INTEGER,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE Industry_income_rank (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_industry_income_rank INTEGER,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE International_outlook_rank (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_international_outlook_rank INTEGER,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE citations_rank (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    scores_citations_rank INTEGER,
    PRIMARY KEY (name, Time, Ranking_Type)
);



CREATE TABLE Countries (
    countryName TEXT PRIMARY KEY

);

CREATE TABLE Universities (
    name TEXT,
    Region TEXT,
    Ranking_Type Text,
    PRIMARY KEY (name,Ranking_Type)


);

CREATE TABLE subject_offered(
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    subject TEXT,
    PRIMARY KEY (name, Time, Ranking_Type, subject)
);
CREATE TABLE  student_information(
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    stats_number_students TEXT,
    stats_student_staff_ratio TEXT,
    stats_pc_intl_students TEXT,
    stats_female_male_ratio TEXT,
    stats_proportion_of_isr TEXT,
    PRIMARY KEY (name, Time)
);

CREATE INDEX index_theWorldUniversityRanking
ON The_World_University_Ranking(name,Time,Ranking_Type);

----------------------------------------------------------------------------------------------------





DO $$
DECLARE
    year INTEGER;
    file_path TEXT;
BEGIN
    FOR year IN 2011..2015 LOOP
    CREATE TEMP TABLE Temp_Table (
    rank_order TEXT,
    rank TEXT,
    name TEXT,
    scores_overall TEXT,
    scores_overall_rank INTEGER,
    scores_teaching TEXT,
    scores_teaching_rank INTEGER,
    scores_international_outlook TEXT,
    scores_international_outlook_rank INTEGER,
    scores_industry_income TEXT,
    scores_industry_income_rank INTEGER,
    scores_research TEXT,
    scores_research_rank INTEGER,
    scores_citations TEXT,
    scores_citations_rank integer,
    location TEXT,
    aliases TEXT,
    closed BOOLEAN,
    unaccredited BOOLEAN
    );


        file_path := '/var/lib/postgresql/data1/THE World University Rankings 2011-2024/' || year || '_rankings.csv';

    EXECUTE format(
    'COPY Temp_Table
     FROM %L WITH (FORMAT CSV, DELIMITER '','', HEADER TRUE, NULL ''-'')',
    file_path);


        INSERT INTO The_World_University_Ranking (
                name,
                Time,
                Ranking_Type,
                scores_research ,
                scores_teaching ,
                scores_industry_income,
                scores_international_outlook,
                scores_citations
        )
        SELECT
            name,
            year,
            'The world university ranking',
            scores_research,
            scores_teaching,
            scores_industry_income,
            scores_international_outlook,
            scores_citations
        FROM Temp_Table
      ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;



        INSERT INTO Scores (
            name,
            Time,
            Ranking_Type,
            scores_overall
        )
        SELECT
            name,
            year, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_overall
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


        INSERT INTO Rank (
            name,
            Time,
            Ranking_Type,
            rank,
            scores_overall_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            rank,
            scores_overall_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

        INSERT INTO uniinfo (
            name,
            time,
            ranking_type,
            uncredited,
            closed,
            aliases,
            location
            )
        SELECT
            name,
            year, -- Replace with your desired year
            'The world university ranking',
            unaccredited,
            closed,
            aliases,
            location
        FROM Temp_Table
        ON CONFLICT (name, time, ranking_type) DO NOTHING;

       INSERT INTO ResearchRank (
        name,
        Time,
        Ranking_Type,
        scores_research_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_research_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO International_outlook_rank (
            name,
            Time,
            Ranking_Type,
            scores_international_outlook_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_international_outlook_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;



        INSERT INTO TeachingRank (
        name,
        Time,
        Ranking_Type,
        scores_teaching_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_teaching_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO Industry_income_rank (
         name,
         Time,
         Ranking_Type,
         scores_industry_income_rank
       )

        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_industry_income_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO TeachingRank (
        name,
        Time,
        Ranking_Type,
        scores_teaching_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_teaching_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO citations_rank (
            name,
            Time,
            Ranking_Type ,
            scores_citations_rank
       )

        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_citations_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


       INSERT INTO Countries (
            countryName
       )
        SELECT
            location
        FROM Temp_Table
        ON CONFLICT (countryName) DO NOTHING;

        INSERT INTO Universities (
            name,
            Region,
            Ranking_Type
       )
        SELECT
            name,
            CASE
                WHEN location IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN location IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
                                '''United_States''', '8nited_States', 'UInited_States', 'UMited_States',
                                'UNITED_STATES', 'Uaited_States', 'Uited_States', 'Ulnited_States',
                                'Unibed_States', 'Unied_States', 'Unieted_States', 'Unimed_States',
                                'UnitSd_States', 'UniteAd_States', 'Uniteb_States', 'United_Ktates',
                                'United_Sates', 'United_St9ates', 'United_StOtes', 'United_Sta4tes',
                                'United_StaOes', 'United_StaUes', 'United_StaVes', 'United_Staes',
                                'United_Staotes', 'United_Stat3s', 'United_StatJs', 'United_State',
                                'United_State2s', 'United_StateC', 'United_StateGs', 'United_Statep',
                                'United_States', 'United_Statkes', 'United_Statms', 'United_Stats',
                                'United_Stjtes', 'United_Sttes', 'United_Swtates', 'United_dStates',
                                'United_ftates', 'United_sStates', 'United_tates', 'United_ytates',
                                'UnitedkStates', 'Unitedl_States', 'Unitekd_States', 'Unitemd_States',
                                'Unitkd_States', 'Unzted_States', 'nited_States', 'nnited_States',
                                'vnited_States', 'Unite_States') THEN 'United States'
                WHEN location IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN location IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE location
            END AS location,
            'The world university ranking'

        FROM Temp_Table
        ON CONFLICT (name, Ranking_Type) DO NOTHING;



    DROP TABLE Temp_Table;

    END LOOP;
END $$;
-----------------------------------------------------
--2016-2023

DO $$
DECLARE
    year INTEGER;
    file_path TEXT;
BEGIN
    FOR year IN 2016..2023 LOOP
    CREATE TEMP TABLE Temp_Table (
    rank_order TEXT,
    rank TEXT,
    name TEXT,
    scores_overall TEXT,
    scores_overall_rank INTEGER,
    scores_teaching TEXT,
    scores_teaching_rank INTEGER,
    scores_international_outlook TEXT,
    scores_international_outlook_rank INTEGER,
    scores_industry_income TEXT,
    scores_industry_income_rank INTEGER,
    scores_research TEXT,
    scores_research_rank INTEGER,
    scores_citations TEXT,
    scores_citations_rank integer,
    location TEXT,
    stats_number_students TEXT,
    stats_student_staff_ratio TEXT,
    stats_pc_intl_students TEXT,
    stats_female_male_ratio TEXT,
    aliases TEXT,
    closed BOOLEAN,
    unaccredited BOOLEAN
    );

        file_path := '/var/lib/postgresql/data1/THE World University Rankings 2011-2024/' || year || '_rankings.csv';

    EXECUTE format(
    'COPY Temp_Table
     FROM %L WITH (FORMAT CSV, DELIMITER '','', HEADER TRUE, NULL ''-'')',
    file_path);


        INSERT INTO The_World_University_Ranking (
                name,
                Time,
                Ranking_Type,
                scores_research ,
                scores_teaching ,
                scores_industry_income,
                scores_international_outlook,
                scores_citations
        )
        SELECT
            name,
            year,
            'The world university ranking',
            scores_research,
            scores_teaching,
            scores_industry_income,
            scores_international_outlook,
            scores_citations
        FROM Temp_Table
      ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;



        INSERT INTO Scores (
            name,
            Time,
            Ranking_Type,
            scores_overall
        )
        SELECT
            name,
            year, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_overall
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


        INSERT INTO Rank (
            name,
            Time,
            Ranking_Type,
            rank,
            scores_overall_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            rank,
            scores_overall_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

        INSERT INTO uniinfo (
            name,
            time,
            Ranking_Type,
            uncredited,
            closed,
            aliases,
            location
            )
        SELECT
            name,
            year, -- Replace with your desired year
            'The world university ranking',
            unaccredited,
            closed,
            aliases,
            location
        FROM Temp_Table
         ON CONFLICT (name, time, Ranking_Type) DO NOTHING;

       INSERT INTO ResearchRank (
        name,
        Time,
        Ranking_Type,
        scores_research_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_research_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO International_outlook_rank (
            name,
            Time,
            Ranking_Type,
            scores_international_outlook_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_international_outlook_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;



        INSERT INTO TeachingRank (
        name,
        Time,
        Ranking_Type,
        scores_teaching_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_teaching_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO Industry_income_rank (
         name,
         Time,
         Ranking_Type,
         scores_industry_income_rank
       )

        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_industry_income_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO TeachingRank (
        name,
        Time,
        Ranking_Type,
        scores_teaching_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_teaching_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO citations_rank (
            name,
            Time,
            Ranking_Type ,
            scores_citations_rank
       )

        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_citations_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


       INSERT INTO Countries (
            countryName
       )
        SELECT
            location
        FROM Temp_Table
        ON CONFLICT (countryName) DO NOTHING;

        INSERT INTO Universities (
            name,
            Region,
            Ranking_Type
       )
        SELECT
            name,
            CASE
                WHEN location IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN location IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
                                '''United_States''', '8nited_States', 'UInited_States', 'UMited_States',
                                'UNITED_STATES', 'Uaited_States', 'Uited_States', 'Ulnited_States',
                                'Unibed_States', 'Unied_States', 'Unieted_States', 'Unimed_States',
                                'UnitSd_States', 'UniteAd_States', 'Uniteb_States', 'United_Ktates',
                                'United_Sates', 'United_St9ates', 'United_StOtes', 'United_Sta4tes',
                                'United_StaOes', 'United_StaUes', 'United_StaVes', 'United_Staes',
                                'United_Staotes', 'United_Stat3s', 'United_StatJs', 'United_State',
                                'United_State2s', 'United_StateC', 'United_StateGs', 'United_Statep',
                                'United_States', 'United_Statkes', 'United_Statms', 'United_Stats',
                                'United_Stjtes', 'United_Sttes', 'United_Swtates', 'United_dStates',
                                'United_ftates', 'United_sStates', 'United_tates', 'United_ytates',
                                'UnitedkStates', 'Unitedl_States', 'Unitekd_States', 'Unitemd_States',
                                'Unitkd_States', 'Unzted_States', 'nited_States', 'nnited_States',
                                'vnited_States', 'Unite_States') THEN 'United States'
                WHEN location IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN location IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE location
            END AS location,
            'The world university ranking'
        FROM Temp_Table
        ON CONFLICT (name, Ranking_Type) DO NOTHING;

        INSERT INTO student_information (
                name,
                Time,
                Ranking_Type,
                stats_number_students,
                stats_student_staff_ratio,
                stats_pc_intl_students,
                stats_female_male_ratio
           )
            SELECT
                name,
                year AS Time, -- Replace with your desired year
                'The world university ranking' AS Ranking_Type,
                stats_number_students,
                stats_student_staff_ratio,
                stats_pc_intl_students,
                stats_female_male_ratio
            FROM Temp_Table;



    DROP TABLE Temp_Table;

    END LOOP;

END $$;
----------------------------------------------
--2024
DO $$
DECLARE
    year INTEGER;
    file_path TEXT;
BEGIN
    year := 2024;
    CREATE TEMP TABLE Temp_Table (
    rank_order TEXT,
    rank TEXT,
    name TEXT,
    scores_overall TEXT,
    scores_overall_rank INTEGER,
    scores_teaching TEXT,
    scores_teaching_rank INTEGER,
    scores_international_outlook TEXT,
    scores_international_outlook_rank INTEGER,
    scores_industry_income TEXT,
    scores_industry_income_rank INTEGER,
    scores_research TEXT,
    scores_research_rank INTEGER,
    scores_citations TEXT,
    scores_citations_rank integer,
    location TEXT,
    stats_number_students TEXT,
    stats_student_staff_ratio TEXT,
    stats_pc_intl_students TEXT,
    stats_female_male_ratio TEXT,
    stats_proportion_of_isr TEXT,
    aliases TEXT,
    closed BOOLEAN,
    unaccredited BOOLEAN
    );

        file_path := '/var/lib/postgresql/data1/THE World University Rankings 2011-2024/' || '2024' || '_rankings.csv';

    EXECUTE format(
    'COPY Temp_Table
     FROM %L WITH (FORMAT CSV, DELIMITER '','', HEADER TRUE, NULL ''-'')',
    file_path);


        INSERT INTO The_World_University_Ranking (
                name,
                Time,
                Ranking_Type,
                scores_research ,
                scores_teaching ,
                scores_industry_income,
                scores_international_outlook,
                scores_citations
        )
        SELECT
            name,
            year,
            'The world university ranking',
            scores_research,
            scores_teaching,
            scores_industry_income,
            scores_international_outlook,
            scores_citations
        FROM Temp_Table
      ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;



        INSERT INTO Scores (
            name,
            Time,
            Ranking_Type,
            scores_overall
        )
        SELECT
            name,
            year, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_overall
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


        INSERT INTO Rank (
            name,
            Time,
            Ranking_Type,
            rank,
            scores_overall_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            rank,
            scores_overall_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

        INSERT INTO uniinfo (
            name,
            time,
            Ranking_Type,
            uncredited,
            closed,
            aliases,
            location
            )
        SELECT
            name,
            year, -- Replace with your desired year
            'The world university ranking',
            unaccredited,
            closed,
            aliases,
            location
        FROM Temp_Table
         ON CONFLICT (name, time, Ranking_Type) DO NOTHING;

       INSERT INTO ResearchRank (
        name,
        Time,
        Ranking_Type,
        scores_research_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_research_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO International_outlook_rank (
            name,
            Time,
            Ranking_Type,
            scores_international_outlook_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_international_outlook_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;



        INSERT INTO TeachingRank (
        name,
        Time,
        Ranking_Type,
        scores_teaching_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_teaching_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO Industry_income_rank (
         name,
         Time,
         Ranking_Type,
         scores_industry_income_rank
       )

        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_industry_income_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO TeachingRank (
        name,
        Time,
        Ranking_Type,
        scores_teaching_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_teaching_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

       INSERT INTO citations_rank (
            name,
            Time,
            Ranking_Type ,
            scores_citations_rank
       )

        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'The world university ranking' AS Ranking_Type, -- Replace with your desired ranking type
            scores_citations_rank
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


       INSERT INTO Countries (
            countryName
       )
        SELECT
            location
        FROM Temp_Table
        ON CONFLICT (countryName) DO NOTHING;

        INSERT INTO Universities (
            name,
            Region,
            Ranking_Type
       )
        SELECT
            name,
            CASE
                WHEN location IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN location IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
                                '''United_States''', '8nited_States', 'UInited_States', 'UMited_States',
                                'UNITED_STATES', 'Uaited_States', 'Uited_States', 'Ulnited_States',
                                'Unibed_States', 'Unied_States', 'Unieted_States', 'Unimed_States',
                                'UnitSd_States', 'UniteAd_States', 'Uniteb_States', 'United_Ktates',
                                'United_Sates', 'United_St9ates', 'United_StOtes', 'United_Sta4tes',
                                'United_StaOes', 'United_StaUes', 'United_StaVes', 'United_Staes',
                                'United_Staotes', 'United_Stat3s', 'United_StatJs', 'United_State',
                                'United_State2s', 'United_StateC', 'United_StateGs', 'United_Statep',
                                'United_States', 'United_Statkes', 'United_Statms', 'United_Stats',
                                'United_Stjtes', 'United_Sttes', 'United_Swtates', 'United_dStates',
                                'United_ftates', 'United_sStates', 'United_tates', 'United_ytates',
                                'UnitedkStates', 'Unitedl_States', 'Unitekd_States', 'Unitemd_States',
                                'Unitkd_States', 'Unzted_States', 'nited_States', 'nnited_States',
                                'vnited_States', 'Unite_States') THEN 'United States'
                WHEN location IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN location IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE location
            END AS location,
            'The world university ranking'
        FROM Temp_Table
        ON CONFLICT (name, Ranking_Type) DO NOTHING;

        INSERT INTO student_information (
                name,
                Time,
                Ranking_Type,
                stats_number_students,
                stats_student_staff_ratio,
                stats_pc_intl_students,
                stats_female_male_ratio,
                stats_proportion_of_isr
           )
            SELECT
                name,
                year AS Time, -- Replace with your desired year
                'The world university ranking' AS Ranking_Type,
                stats_number_students,
                stats_student_staff_ratio,
                stats_pc_intl_students,
                stats_female_male_ratio,
                stats_proportion_of_isr
            FROM Temp_Table;



    DROP TABLE Temp_Table;



END $$;
----------------------------------------------
--subjects offered --> 2011-2024

DO $$
DECLARE
    year INTEGER;
    file_path TEXT;
BEGIN
    FOR year IN 2016..2024 LOOP
    CREATE TEMP TABLE Temp_Table (
        name Text,
        year INTEGER,
        subject_offered Text

    );


        file_path := '/var/lib/postgresql/data1/THE World University Rankings 2011-2024/' || year || '_rankings_normalized.csv';

    EXECUTE format(
    'COPY Temp_Table
     FROM %L WITH (FORMAT CSV, DELIMITER '','', HEADER TRUE, NULL ''-'')',
    file_path);


        INSERT INTO subject_offered (
            name,
            Time,
            Ranking_Type,
            subject
        )
        SELECT
            name,
            Temp_Table.year,
            'The world university ranking' AS Ranking_Type,
            subject_offered
        FROM Temp_Table
       ON CONFLICT (name, Time, Ranking_Type, subject) DO NOTHING;




    DROP TABLE Temp_Table;

    END LOOP;
END $$;