create table additional_information
(
    name             text    not null
        references region
        constraint additional_information_name_fkey1
            references symbols,
    time             integer not null,
    ranking_type     text    not null,
    score            text,
    rank             text,
    region_rank      text,
    region           text,
    code             text,
    logo             text,
    indicator_pcp    text,
    indicator_award  text,
    indicator_hici   text,
    indicator_pub    text,
    indicator_ns     text,
    indicator_alumni text,
    primary key (name, time, ranking_type),
    foreign key (name, time, ranking_type) references academic_ranking,
    constraint additional_information_name_time_ranking_type_fkey1
        foreign key (name, time, ranking_type) references rankingtable,
    constraint additional_information_name_time_ranking_type_fkey2
        foreign key (name, time, ranking_type) references scoretable
);

alter table additional_information
    owner to demo2;

