create table unesco
(
    location   text    not null,
    country    text    not null,
    time       integer not null,
    value      double precision,
    flag_codes text,
    indicator  text    not null,
    demo_ind   text,
    natmon_ind text,
    indicator_ text,
    flags      text,
    primary key (location, country, time, indicator)
);

alter table unesco
    owner to demo2;

create index index_unesco
    on unesco (location, country, time, indicator);

