create table teachingrank
(
    name                 text    not null,
    time                 integer not null,
    ranking_type         text    not null,
    scores_teaching_rank integer,
    primary key (name, time, ranking_type)
);

alter table teachingrank
    owner to demo2;

