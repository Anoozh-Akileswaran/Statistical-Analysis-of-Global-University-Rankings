create table scoretable
(
    name         text    not null,
    time         integer not null,
    ranking_type text    not null,
    score        text,
    primary key (name, time, ranking_type)
);

alter table scoretable
    owner to demo2;

