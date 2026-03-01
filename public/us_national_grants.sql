create table us_national_grants
(
    grantnumber         text not null
        primary key,
    granttype           varchar(255),
    firstname           varchar(255),
    middlename          varchar(255),
    lastname            varchar(255),
    institution         varchar(255),
    city                varchar(255),
    state               varchar(255),
    postalcode          varchar(20),
    country             varchar(255),
    commissiondate      date,
    yearawarded         text,
    projecttitle        varchar(255),
    program             varchar(255),
    division            varchar(255),
    grantamountapproved money,
    finalgrantaward     money,
    grantstartdate      date,
    grantenddate        date,
    projectdescription  text
);

alter table us_national_grants
    owner to demo2;

