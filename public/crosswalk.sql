create table crosswalk
(
    "OPEID"         integer not null,
    "IPEDSMatch"    text,
    "AddMatch"      text,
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
    primary key ("OPEID", "Year")
);

alter table crosswalk
    owner to demo2;

