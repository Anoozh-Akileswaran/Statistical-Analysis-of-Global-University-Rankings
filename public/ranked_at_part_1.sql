create table ranked_at_part_1
(
    name             text    not null,
    university_name  text,
    time             integer not null,
    ranking_type     text    not null,
    indicator_pcp    text,
    indicator_award  text,
    indicator_hici   text,
    indicator_pub    text,
    indicator_ns     text,
    indicator_alumni text,
    region           text,
    primary key (name, time, ranking_type),
    foreign key (name, time, ranking_type) references academic_ranking,
    foreign key (name, ranking_type) references universities
);

alter table ranked_at_part_1
    owner to demo2;

