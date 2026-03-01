create table mappedtoindicatoridglobalinnovationindex
(
    "Economy Name" text not null,
    "Indicator ID" text not null
        references indicatoridmapping,
    "Indicator"    text,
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
    constraint "mappedtoindicatoridglobalinno_Economy Name_Indicator ID_At_fkey"
        foreign key ("Economy Name", "Indicator ID", "Attribute 1") references globalinnovationindex
);

alter table mappedtoindicatoridglobalinnovationindex
    owner to demo2;

