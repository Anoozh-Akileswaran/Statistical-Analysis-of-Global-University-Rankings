create table indicatoridmapping
(
    "Indicator ID" text not null
        primary key,
    "Indicator"    text
);

alter table indicatoridmapping
    owner to demo2;

