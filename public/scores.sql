create table scores
(
    name           text    not null,
    time           integer not null,
    ranking_type   text    not null,
    scores_overall text,
    primary key (name, time, ranking_type)
);

alter table scores
    owner to demo2;

