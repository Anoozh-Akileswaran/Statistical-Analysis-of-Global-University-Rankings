
DROP TABLE if exists UNESCO CASCADE;
DROP INDEX IF EXISTS index_unesco;
CREATE TABLE IF NOT EXISTS UNESCO(
    Location TEXT,
    Country TEXT,
    Time INTEGER,
    Value FLOAT,
    Flag_codes TEXT,
    Indicator TEXT,
    DEMO_IND TEXT,
    NATMON_IND TEXT,
    INDICATOR_ TEXT,
    Flags TEXT,
    PRIMARY KEY (Location, Country,Time, Indicator)
);

CREATE INDEX index_unesco
ON UNESCO(Location, Country, Time, Indicator);
---------------------------------------
DO $$
DECLARE
    file_name TEXT;                   -- Stores the current file name
    directory_path TEXT := '/var/lib/postgresql/data1/UNESCO data education/'; -- Directory path
    file_path TEXT;                   -- Full path to the current file
BEGIN


    -- Loop through all files in the directory
    FOR file_name IN
        SELECT pg_ls_dir(directory_path) -- List all files in the directory

    LOOP
         CREATE TEMP TABLE Temp_Table (
             NATMON_IND TEXT,
             Indicator TEXT,
             LOCATION TEXT,
             Country TEXT,
             "TIME" INTEGER,
             Time INTEGER,
             Value FLOAT,
             Flag_Codes TEXT,
             Flags TEXT

            );



        -- Construct the full file path
        file_path := directory_path || file_name;
            EXECUTE format(
            'COPY Temp_Table FROM %L DELIMITER '','' CSV HEADER;',
            file_path

        );



          INSERT INTO UNESCO(
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            DEMO_IND,
            NATMON_IND,
            INDICATOR_,
            Flags
        )
        SELECT
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            NULL,
            NATMON_IND,
            NULL,
            Flags

        FROM Temp_Table
        ON CONFLICT (Location, Country,Time, Indicator) DO NOTHING;


        DROP TABLE Temp_Table;
    END LOOP;
END $$;

-----------------------------------------------------------------

DO $$
DECLARE
    file_name TEXT;                   -- Stores the current file name
    directory_path TEXT := '/var/lib/postgresql/data1/UNESCO data socioeconomie/'; -- Directory path
    file_path TEXT;                   -- Full path to the current file
BEGIN


    -- Loop through all files in the directory
    FOR file_name IN
        SELECT pg_ls_dir(directory_path) -- List all files in the directory
    LOOP


         CREATE TEMP TABLE Temp_Table (
             DEMO_IND TEXT,
             Indicator TEXT,
             LOCATION TEXT,
             Country TEXT,
             "TIME" INTEGER,
             Time INTEGER,
             Value FLOAT,
             Flag_Codes TEXT,
             Flags TEXT

            );


        -- Construct the full file path
        file_path := directory_path || file_name;
            EXECUTE format(
            'COPY Temp_Table FROM %L DELIMITER '','' CSV HEADER;',
            file_path
        );


          INSERT INTO UNESCO(
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            DEMO_IND,
            INDICATOR_,
            NATMON_IND,
            Flags
        )
        SELECT
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            DEMO_IND,
            NULL,
            NULL,
            Flags

        FROM Temp_Table
        ON CONFLICT (Location, Country,Time, Indicator) DO NOTHING;


        DROP TABLE Temp_Table;
    END LOOP;
END $$;

----------------------------------------------------------


DO $$
DECLARE
    file_name TEXT;                   -- Stores the current file name
    directory_path TEXT := '/var/lib/postgresql/data1/UNESCO Demographic/'; -- Directory path
    file_path TEXT;                   -- Full path to the current file
BEGIN


    -- Loop through all files in the directory
    FOR file_name IN
        SELECT pg_ls_dir(directory_path) -- List all files in the directory

    LOOP


         CREATE TEMP TABLE Temp_Table (
             DEMO_IND TEXT,
             Indicator TEXT,
             LOCATION TEXT,
             Country TEXT,
             "TIME" INTEGER,
             Time INTEGER,
             Value FLOAT,
             Flag_Codes TEXT,
             Flags TEXT

            );


        -- Construct the full file path
        file_path := directory_path || file_name;
            EXECUTE format(
            'COPY Temp_Table FROM %L DELIMITER '','' CSV HEADER;',
            file_path
        );


          INSERT INTO UNESCO(
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            DEMO_IND,
            INDICATOR_,
            NATMON_IND,
            Flags
        )
        SELECT
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            DEMO_IND,
            NULL,
            NULL,
            Flags

        FROM Temp_Table
        ON CONFLICT (Location, Country,Time, Indicator) DO NOTHING;


        DROP TABLE Temp_Table;
    END LOOP;
END $$;

--------------------------------------------------------------


DO $$
DECLARE
    file_name TEXT;                   -- Stores the current file name
    directory_path TEXT := '/var/lib/postgresql/data1/UNESCO Research, Innovation/'; -- Directory path
    file_path TEXT;                   -- Full path to the current file
BEGIN


    -- Loop through all files in the directory
    FOR file_name IN
        SELECT pg_ls_dir(directory_path) -- List all files in the directory
    LOOP


         CREATE TEMP TABLE Temp_Table (
             INDICATOR_ TEXT,
             Indicator TEXT,
             LOCATION TEXT,
             Country TEXT,
             "TIME" INTEGER,
             Time INTEGER,
             Value FLOAT,
             Flag_Codes TEXT,
             Flags TEXT

            );


        -- Construct the full file path
        file_path := directory_path || file_name;
            EXECUTE format(
            'COPY Temp_Table FROM %L DELIMITER '','' CSV HEADER;',
            file_path
        );


          INSERT INTO UNESCO(
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            DEMO_IND,
            Indicator_,
            NATMON_IND,
            Flags
        )
        SELECT
            Location,
            Country,
            Time,
            Value,
            Flag_codes,
            Indicator,
            NULL,
            INDICATOR_,
            NULL,
            Flags

        FROM Temp_Table
        ON CONFLICT (Location, Country,Time, Indicator) DO NOTHING;

        DROP TABLE Temp_Table;
    END LOOP;
END $$;


