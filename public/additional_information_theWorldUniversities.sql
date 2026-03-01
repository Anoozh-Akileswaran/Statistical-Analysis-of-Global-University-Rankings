create table "additional_information_theWorldUniversities"
(
    name                              text    not null,
    time                              integer not null,
    ranking_type                      text    not null,
    scores_research                   text,
    scores_teaching                   text,
    scores_industry_income            text,
    scores_international_outlook      text,
    scores_citations                  text,
    scores_overall                    text,
    rank                              text,
    scores_overall_rank               integer,
    scores_research_rank              integer,
    scores_teaching_rank              integer,
    scores_industry_income_rank       integer,
    scores_international_outlook_rank integer,
    scores_citations_rank             integer,
    uncredited                        boolean,
    closed                            boolean,
    aliases                           text,
    location                          text,
    primary key (name, time, ranking_type),
    constraint "additional_information_theWorldUniv_name_time_ranking_type_fkey"
        foreign key (name, time, ranking_type) references the_world_university_ranking,
    constraint "additional_information_theWorldUni_name_time_ranking_type_fkey1"
        foreign key (name, time, ranking_type) references scores,
    constraint "additional_information_theWorldUni_name_time_ranking_type_fkey2"
        foreign key (name, time, ranking_type) references researchrank,
    constraint "additional_information_theWorldUni_name_time_ranking_type_fkey3"
        foreign key (name, time, ranking_type) references teachingrank,
    constraint "additional_information_theWorldUni_name_time_ranking_type_fkey4"
        foreign key (name, time, ranking_type) references industry_income_rank,
    constraint "additional_information_theWorldUni_name_time_ranking_type_fkey5"
        foreign key (name, time, ranking_type) references international_outlook_rank,
    constraint "additional_information_theWorldUni_name_time_ranking_type_fkey6"
        foreign key (name, time, ranking_type) references citations_rank,
    constraint "additional_information_theWorldUni_name_time_ranking_type_fkey7"
        foreign key (name, time, ranking_type) references uniinfo
);

alter table "additional_information_theWorldUniversities"
    owner to demo2;

