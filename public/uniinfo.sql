create table uniinfo
(
    name         text    not null,
    time         integer not null,
    ranking_type text    not null,
    uncredited   boolean,
    closed       boolean,
    aliases      text,
    location     text,
    primary key (name, time, ranking_type)
);

alter table uniinfo
    owner to demo2;

