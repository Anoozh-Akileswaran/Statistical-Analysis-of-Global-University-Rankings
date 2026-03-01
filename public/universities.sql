create table universities
(
    name         text not null,
    region       text,
    ranking_type text not null,
    primary key (name, ranking_type)
);

alter table universities
    owner to demo2;

