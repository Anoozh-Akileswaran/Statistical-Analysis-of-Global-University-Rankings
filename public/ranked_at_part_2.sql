create table ranked_at_part_2
(
    name                         text    not null,
    university_name              text,
    time                         integer not null,
    ranking_type                 text    not null,
    scores_research              text,
    scores_teaching              text,
    scores_industry_income       text,
    scores_international_outlook text,
    scores_citations             text,
    primary key (name, time, ranking_type),
    foreign key (name, time, ranking_type) references the_world_university_ranking,
    foreign key (university_name, ranking_type) references universities
);

alter table ranked_at_part_2
    owner to demo2;

