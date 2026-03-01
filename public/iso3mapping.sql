create table iso3mapping
(
    "Economy Name" text not null
        primary key,
    "Economy ISO3" text
);

alter table iso3mapping
    owner to demo2;

