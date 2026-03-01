create table "OECD"
(
    structure             text,
    structure_id          text,
    structure_name        text,
    "ACTION"              text,
    "LOCATION"            text,
    country               text not null,
    "INDICATOR"           text,
    indicator             text not null,
    "SUBJECT"             text,
    subject               text not null,
    "MEASURE"             text,
    measure               text not null,
    "FREQUENCY"           text,
    frequency             text,
    time_period           text not null,
    time                  text,
    "OBS_VALUE"           text,
    observation_value     text,
    "OBS_STATUS"          text,
    observation_status    text,
    "UNIT_MEASURE"        text,
    unit_of_measures      text,
    "UNIT_MULT"           text,
    multiplier            text,
    base_per              text,
    base_reference_period text,
    primary key (country, time_period, indicator, subject, measure)
);

alter table "OECD"
    owner to demo2;

create index index_oecd
    on "OECD" (country, time_period, indicator, subject, measure);

