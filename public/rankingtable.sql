create table rankingtable
(
    name         text    not null,
    time         integer not null,
    ranking_type text    not null,
    rank         text,
    region_rank  text,
    primary key (name, time, ranking_type)
);

alter table rankingtable
    owner to demo2;

