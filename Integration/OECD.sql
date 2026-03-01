DROP TABLE if exists "OECD" CASCADE ;
DROP INDEX IF EXISTS index_OECD;

CREATE TABLE "OECD"(
    STRUCTURE TEXT,
    STRUCTURE_ID TEXT,
    STRUCTURE_NAME TEXT,
    "ACTION" TEXT,
    "LOCATION" TEXT,
    Country TEXT,
    "INDICATOR" TEXT,
    Indicator TEXT,
    "SUBJECT" TEXT,
    Subject TEXT,
    "MEASURE" TEXT,
    Measure TEXT,
    "FREQUENCY" TEXT,
    Frequency TEXT,
    TIME_PERIOD TEXT,
    Time TEXT,
    "OBS_VALUE" TEXT,
    Observation_Value TEXT,
    "OBS_STATUS" TEXT,
    Observation_Status TEXT,
    "UNIT_MEASURE" TEXT,
    Unit_of_Measures TEXT,
    "UNIT_MULT" TEXT,
    Multiplier TEXT,
    BASE_PER TEXT,
    Base_reference_period TEXT,
    PRIMARY KEY (Country, Time_Period, Indicator, Subject, Measure)
);

CREATE INDEX index_OECD
ON "OECD"(Country,time_period, Indicator, Subject, Measure);

DO $$
DECLARE
    file_name TEXT := '/var/lib/postgresql/data1/OECD,DF_DP_LIVE,+all.csv';                   -- Stores the current file name

BEGIN

 CREATE TEMP TABLE Temp_Table (
             STRUCTURE TEXT,
    STRUCTURE_ID TEXT,
    STRUCTURE_NAME TEXT,
    "ACTION" TEXT,
    "LOCATION" TEXT,
    Country TEXT,
    "INDICATOR" TEXT,
    Indicator TEXT,
    "SUBJECT" TEXT,
    Subject TEXT,
    "MEASURE" TEXT,
    Measure TEXT,
    "FREQUENCY" TEXT,
    Frequency TEXT,
    TIME_PERIOD TEXT,
    Time TEXT,
    "OBS_VALUE" TEXT,
    Observation_Value TEXT,
    "OBS_STATUS" TEXT,
    Observation_Status TEXT,
    "UNIT_MEASURE" TEXT,
    Unit_of_Measures TEXT,
    "UNIT_MULT" TEXT,
    Multiplier TEXT,
    BASE_PER TEXT,
    Base_reference_period TEXT

    );

EXECUTE format(
    'COPY Temp_Table
     FROM %L WITH (FORMAT CSV, DELIMITER '','', HEADER TRUE, NULL ''-'')',
    file_name);


     INSERT INTO "OECD"(
    STRUCTURE,
    STRUCTURE_ID ,
    STRUCTURE_NAME ,
    "ACTION" ,
    "LOCATION" ,
    Country ,
    "INDICATOR" ,
    Indicator ,
    "SUBJECT" ,
    Subject ,
    "MEASURE" ,
    Measure ,
    "FREQUENCY" ,
    Frequency ,
    TIME_PERIOD ,
    Time ,
    "OBS_VALUE" ,
    Observation_Value ,
    "OBS_STATUS" ,
    Observation_Status ,
    "UNIT_MEASURE" ,
    Unit_of_Measures ,
    "UNIT_MULT" ,
    Multiplier ,
    BASE_PER ,
    Base_reference_period
    )
        SELECT
        STRUCTURE,
        STRUCTURE_ID ,
        STRUCTURE_NAME ,
        "ACTION" ,
        "LOCATION" ,
        Country ,
        "INDICATOR" ,
        Indicator ,
        "SUBJECT" ,
        Subject ,
        "MEASURE" ,
        Measure ,
        "FREQUENCY" ,
        Frequency ,
        TIME_PERIOD ,
        Time ,
        "OBS_VALUE" ,
        Observation_Value ,
        "OBS_STATUS" ,
        Observation_Status ,
        "UNIT_MEASURE" ,
        Unit_of_Measures ,
        "UNIT_MULT" ,
        Multiplier ,
        BASE_PER ,
        Base_reference_period

        FROM Temp_Table
        ON CONFLICT (Country, Time_Period, Indicator, Subject, Measure) DO NOTHING;

DROP TABLE Temp_Table;
END $$;
