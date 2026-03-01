DROP TABLE IF EXISTS US_National_Grants CASCADE ;

CREATE TABLE US_National_Grants (
    GrantNumber TEXT PRIMARY KEY,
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
    ProjectDescription TEXT


);


DO $$
DECLARE
    file_name TEXT := '/var/lib/postgresql/data1/US national grants.csv';                   -- Stores the current file name

BEGIN

 CREATE TEMP TABLE Temp_Table (
         GrantNumber TEXT PRIMARY KEY,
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
    "Program" VARCHAR(255),
    Division VARCHAR(255),
    GrantAmountApproved money,
    FinalGrantAward money,
    GrantStartDate DATE,
    GrantEndDate DATE,
    ProjectDescription TEXT


    );

EXECUTE format(
    'COPY Temp_Table
     FROM %L WITH (FORMAT CSV, DELIMITER '','', HEADER TRUE, NULL '''')',
    file_name);


     INSERT INTO US_National_Grants(
    GrantNumber,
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
    )
    SELECT
        GrantNumber,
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
        "Program",
        Division,
        GrantAmountApproved,
        FinalGrantAward,
        GrantStartDate,
        GrantEndDate,
        ProjectDescription
        FROM Temp_Table
        ON CONFLICT (GrantNumber) DO NOTHING;

DROP TABLE Temp_Table;
END $$;