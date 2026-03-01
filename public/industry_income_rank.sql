create table industry_income_rank
(
    name                        text    not null,
    time                        integer not null,
    ranking_type                text    not null,
    scores_industry_income_rank integer,
    primary key (name, time, ranking_type)
);

alter table industry_income_rank
    owner to demo2;

