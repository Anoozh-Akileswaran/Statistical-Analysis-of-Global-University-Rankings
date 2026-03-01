DROP TABLE IF EXISTS Academic_Ranking,ScoreTable, RankingTable,Region,Symbols CASCADE ;
DROP INDEX IF EXISTS index_academic_ranking;
-----------------------------------

CREATE TABLE Academic_Ranking (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    Indicator_PCP TEXT,
    Indicator_Award TEXT,
    Indicator_HICI TEXT,
    Indicator_Pub TEXT,
    Indicator_NS Text,
    Indicator_Alumni TEXT,
    region TEXT,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE ScoreTable (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    score TEXT,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE RankingTable (
    name TEXT,
    Time INTEGER,
    Ranking_Type Text,
    rank TEXT,
    region_rank Text,
    PRIMARY KEY (name, Time, Ranking_Type)
);

CREATE TABLE Region (
    name TEXT,
    region TEXT,
    PRIMARY KEY (name)
);

CREATE TABLE Symbols (
    name TEXT,
    code TEXT,
    logo TEXT,
    PRIMARY KEY (name)
);

CREATE INDEX index_academic_ranking
ON Academic_Ranking(name,Time,Ranking_Type);
-------------------------------------------


DO $$
DECLARE
    year int;
    file_path TEXT;
    arr1 int[] := array[2005, 2008, 2009, 2010, 2013, 2014, 2015, 2016, 2019, 2020, 2021, 2023, 2024];
BEGIN
    FOREACH year IN array arr1 LOOP
         CREATE TEMP TABLE Temp_Table (
            name TEXT,
            code TEXT,
            logo TEXT,
            rank TEXT,
            region TEXT,
            region_code TEXT,
            region_ranking TEXT,
            score TEXT,
            indicator_Award TEXT,
            indicator_HiCi TEXT,
            indicator_N_S TEXT,
            indicator_PUB TEXT,
            indicator_PCP TEXT,
            indicator_Alumni TEXT
        );

        file_path := '/var/lib/postgresql/data1/Academic ranking predefined set/group12-' || year || '.csv';

        EXECUTE format(
        'COPY Temp_Table FROM %L WITH (FORMAT CSV, DELIMITER '','' , HEADER FALSE)',
        file_path
        );


        INSERT INTO academic_ranking (
            name, Time, Ranking_Type, Indicator_PCP, Indicator_Award,
            Indicator_HICI, Indicator_Pub, Indicator_NS, Indicator_Alumni, region
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'Academic_Ranking' AS Ranking_Type, -- Replace with your desired ranking type
            indicator_PCP,
            Indicator_Award,
            indicator_HiCi AS Indicator_HICI,
            indicator_PUB AS Indicator_Pub,
            indicator_N_S AS Indicator_NS,
            indicator_Alumni,
            CASE
                WHEN region IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN region IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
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
                WHEN region IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN region IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE region
            END AS region
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


        INSERT INTO scoretable (
            name, Time, Ranking_Type, score
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'Academic_Ranking' AS Ranking_Type, -- Replace with your desired ranking type
            score
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

        INSERT INTO RankingTable (
            name, Time, Ranking_Type,  rank, region_rank
        )
        SELECT
            name,
            year AS Time, -- Replace with your desired year
            'Academic_Ranking' AS Ranking_Type, -- Replace with your desired ranking type
            rank,
        region_ranking
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

        INSERT INTO Region (
            name, region
        )
        SELECT
            CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            CASE
                WHEN region IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN region IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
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
                WHEN region IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN region IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE region
            END AS region
        FROM Temp_Table
        ON CONFLICT (name) DO NOTHING;

        INSERT INTO Symbols (
            name, code, logo
        )
        SELECT
            CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            code,
            logo
        FROM Temp_Table
        ON CONFLICT (name) DO NOTHING;

         INSERT INTO Universities (
            name,
            Region,
            Ranking_Type

       )
        SELECT
            name,
            CASE
                WHEN region IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN region IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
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
                WHEN region IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN region IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE region
            END AS region,
            'Academic_Ranking'
        FROM Temp_Table
        ON CONFLICT (name, Ranking_Type) DO NOTHING;




DROP TABLE Temp_Table;

    END LOOP;
END $$;



-----------------------------------------------------------
--special files

DO $$
DECLARE
    year int;
    file_path TEXT;
    arr1 int[] := array[2003, 2004, 2006, 2007, 2011, 2012, 2017, 2018, 2022];
BEGIN
    FOREACH year IN array arr1 LOOP
         CREATE TEMP TABLE Temp_Table (
            name TEXT,
            code TEXT,
            logo TEXT,
            rank TEXT,
            region TEXT,
            region_code TEXT,
            region_ranking TEXT,
            score TEXT,
            indicator_Award TEXT,
            indicator_HiCi TEXT,
            indicator_N_S TEXT,
            indicator_PUB TEXT,
            indicator_PCP TEXT,
            indicator_Alumni TEXT
        );

        file_path := '/var/lib/postgresql/data1/Academic ranking predefined set/json files/group12-' || year || '.csv';

        EXECUTE format(
        'COPY Temp_Table FROM %L WITH (FORMAT CSV, DELIMITER '','' , HEADER FALSE)',
        file_path
        );


        INSERT INTO academic_ranking (
            name, Time, Ranking_Type, Indicator_PCP, Indicator_Award,
            Indicator_HICI, Indicator_Pub, Indicator_NS, Indicator_Alumni, region
        )
        SELECT
           CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            year AS Time, -- Replace with your desired year
            'Academic_Ranking' AS Ranking_Type, -- Replace with your desired ranking type
            indicator_PCP,
            Indicator_Award,
            indicator_HiCi AS Indicator_HICI,
            indicator_PUB AS Indicator_Pub,
            indicator_N_S AS Indicator_NS,
            indicator_Alumni,
            CASE
                WHEN region IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN region IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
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
                WHEN region IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN region IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE region
            END AS region
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;


        INSERT INTO scoretable (
            name, Time, Ranking_Type, score
        )
        SELECT
           CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            year AS Time, -- Replace with your desired year
            'Academic_Ranking' AS Ranking_Type, -- Replace with your desired ranking type
            score
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

        INSERT INTO RankingTable (
            name, Time, Ranking_Type,  rank, region_rank
        )
        SELECT
           CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            year AS Time, -- Replace with your desired year
            'Academic_Ranking' AS Ranking_Type, -- Replace with your desired ranking type
            rank,
        region_ranking
        FROM Temp_Table
        ON CONFLICT (name, Time, Ranking_Type) DO NOTHING;

        INSERT INTO Region (
            name, region
        )
        SELECT
            CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            CASE
                WHEN region IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN region IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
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
                WHEN region IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN region IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE region
            END AS region
        FROM Temp_Table
        ON CONFLICT (name) DO NOTHING;

        INSERT INTO Symbols (
            name, code, logo
        )
        SELECT
            CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            code,
            logo
        FROM Temp_Table
        ON CONFLICT (name) DO NOTHING;

        INSERT INTO Universities (
            name,
            Region,
            Ranking_Type
       )
        SELECT
             CASE
                WHEN name IS NOT NULL THEN name  -- Use 'name' if it is not NULL
                ELSE code                       -- Otherwise, fall back to 'code'
            END AS name,
            CASE
                WHEN region IN ('"China"', 'xChina', 'tChina', 'Cjina', '''China''', '9hina', 'C1ina', 'C9hina',
                                'CHINA', 'CRina', 'Ch2na', 'ChTina', 'ChVna', 'ChiXa', 'Chia', 'Chin', 'ChinN',
                                'Chinla', 'Chinna', 'Chna', 'Cina', 'cChina', 'hina') THEN 'China'
                WHEN region IN ('United_StateG', 'UJited_States', 'United_SJates', '"United_States"',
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
                WHEN region IN ('''Germany''', '"Germany"', 'GERMANY', 'Gerany', 'Gprmany') THEN 'Germany'
                WHEN region IN ('''United_Kingdom''', 'UNITED_KINGDOM', 'Unit2d_Kingdom', 'Unite2_Kingdom',
                                'Unite3_Kingdom', 'United_Kingdm', 'United_Kingdo', 'United_KingdoG',
                                'United_Kingdom', 'United_Kingldom', 'United_Mingdom', 'Unite_Kingdom') THEN 'United Kingdom'
                ELSE region
            END AS region,
            'Academic_Ranking'
        FROM Temp_Table
        ON CONFLICT (name, Ranking_Type) DO NOTHING;




DROP TABLE Temp_Table;

    END LOOP;
END $$;


