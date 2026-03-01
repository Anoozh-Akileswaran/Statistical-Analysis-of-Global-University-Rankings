create table subject_offered
(
    name         text    not null,
    time         integer not null,
    ranking_type text    not null,
    subject      text,
    primary key (name, time, ranking_type)
);

alter table subject_offered
    owner to demo2;

