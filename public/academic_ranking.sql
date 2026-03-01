create table academic_ranking
(
    name             text    not null,
    time             integer not null,
    ranking_type     text    not null,
    indicator_pcp    text,
    indicator_award  text,
    indicator_hici   text,
    indicator_pub    text,
    indicator_ns     text,
    indicator_alumni text,
    region           text,
    primary key (name, time, ranking_type)
);

alter table academic_ranking
    owner to demo2;

create index index_academic_ranking
    on academic_ranking (name, time, ranking_type);

