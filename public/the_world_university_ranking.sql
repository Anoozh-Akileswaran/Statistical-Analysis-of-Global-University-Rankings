create table the_world_university_ranking
(
    name                         text    not null,
    time                         integer not null,
    ranking_type                 text    not null,
    scores_research              text,
    scores_teaching              text,
    scores_industry_income       text,
    scores_international_outlook text,
    scores_citations             text,
    primary key (name, time, ranking_type)
);

alter table the_world_university_ranking
    owner to demo2;

create index index_theworlduniversityranking
    on the_world_university_ranking (name, time, ranking_type);

