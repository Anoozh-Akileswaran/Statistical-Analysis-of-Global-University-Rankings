create table relatedstatisticinformationcrosswalk
(
    "OPEID"         integer not null,
    "IPEDSMatch"    text,
    "AddMatch"      text,
    name            text    not null,
    region          text,
    ranking_type    text    not null,
    "Source"        integer,
    "PEPSSchname"   text,
    "PEPSLocname"   text,
    "PEPSEligCert"  text,
    "IPEDSInstnm"   text,
    "IPEDSPSET4FLG" integer,
    f1sysnam        text,
    "IPEDSrpt"      integer,
    "OPEIDMain"     integer,
    "IPEDSMain"     text,
    "PY_UNITID"     text,
    "PYNotes"       text,
    "PY_OPEID"      text,
    "COA1"          text,
    "COA2"          text,
    "COA3"          text,
    "COA4"          text,
    "COA5"          text,
    "Year"          integer not null,
    primary key ("OPEID", "Year", name, ranking_type),
    foreign key ("OPEID", "Year") references crosswalk,
    foreign key (name, ranking_type) references universities
);

alter table relatedstatisticinformationcrosswalk
    owner to demo2;

