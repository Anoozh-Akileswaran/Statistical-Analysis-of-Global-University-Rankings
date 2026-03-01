create table rank
(
    name                text    not null,
    time                integer not null,
    ranking_type        text    not null,
    rank                text,
    scores_overall_rank integer,
    primary key (name, time, ranking_type)
);

alter table rank
    owner to demo2;

