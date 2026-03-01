create table citations_rank
(
    name                  text    not null,
    time                  integer not null,
    ranking_type          text    not null,
    scores_citations_rank integer,
    primary key (name, time, ranking_type)
);

alter table citations_rank
    owner to demo2;

