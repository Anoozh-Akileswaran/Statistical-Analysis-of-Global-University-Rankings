create table researchrank
(
    name                 text    not null,
    time                 integer not null,
    ranking_type         text    not null,
    scores_research_rank integer,
    primary key (name, time, ranking_type)
);

alter table researchrank
    owner to demo2;

