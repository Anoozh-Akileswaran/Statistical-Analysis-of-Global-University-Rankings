create table grant_to
(
    name                text not null,
    region              text,
    ranking_type        text not null,
    grantnumber         text not null
        unique
        references us_national_grants,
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
    projectdescription  text,
    primary key (name, ranking_type, grantnumber),
    foreign key (name, ranking_type) references universities
);

alter table grant_to
    owner to demo2;

