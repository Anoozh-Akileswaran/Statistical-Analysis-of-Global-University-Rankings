create table mappedtoisoglobalinnovationindex
(
    "Economy Name" text not null
        references iso3mapping,
    "Economy ISO3" text,
    "Indicator ID" text not null,
    "Attribute 1"  text not null,
    "Partner"      text,
    "Attribute 2"  text,
    "Attribute 3"  text,
    "2013"         double precision,
    "2014"         double precision,
    "2015"         double precision,
    "2016"         double precision,
    "2017"         double precision,
    "2018"         double precision,
    "2019"         double precision,
    "2020"         double precision,
    "2021"         double precision,
    "2022"         double precision,
    primary key ("Economy Name", "Indicator ID", "Attribute 1"),
    constraint "mappedtoisoglobalinnovationin_Economy Name_Indicator ID_At_fkey"
        foreign key ("Economy Name", "Indicator ID", "Attribute 1") references globalinnovationindex
);

alter table mappedtoisoglobalinnovationindex
    owner to demo2;

