create table mappedtoindicatoridglobalcompetitivenessindex
(
    "Economy Name" text not null,
    "Indicator ID" text not null
        references indicatoridmapping,
    "Indicator"    text,
    "Attribute 1"  text not null,
    "Partner"      text,
    "Attribute 2"  text,
    "Attribute 3"  text,
    "2007"         double precision,
    "2008"         double precision,
    "2009"         double precision,
    "2010"         double precision,
    "2011"         double precision,
    "2012"         double precision,
    "2013"         double precision,
    "2014"         double precision,
    "2015"         double precision,
    "2016"         double precision,
    "2017"         double precision,
    primary key ("Economy Name", "Indicator ID", "Attribute 1"),
    constraint "mappedtoindicatoridglobalcomp_Economy Name_Indicator ID_At_fkey"
        foreign key ("Economy Name", "Indicator ID", "Attribute 1") references wefglobalcompetitivenessindex
);

alter table mappedtoindicatoridglobalcompetitivenessindex
    owner to demo2;

