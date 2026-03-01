create table international_outlook_rank
(
    name                              text    not null,
    time                              integer not null,
    ranking_type                      text    not null,
    scores_international_outlook_rank integer,
    primary key (name, time, ranking_type)
);

alter table international_outlook_rank
    owner to demo2;

