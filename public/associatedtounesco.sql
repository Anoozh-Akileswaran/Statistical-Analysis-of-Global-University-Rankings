create table associatedtounesco
(
    location    text    not null,
    country     text    not null,
    countryname text
        references countries,
    time        integer not null,
    value       double precision,
    flag_codes  text,
    indicator   text    not null,
    demo_ind    text,
    natmon_ind  text,
    indicator_  text,
    flags       text,
    primary key (location, country, time, indicator),
    foreign key (location, country, time, indicator) references unesco
);

alter table associatedtounesco
    owner to demo2;

