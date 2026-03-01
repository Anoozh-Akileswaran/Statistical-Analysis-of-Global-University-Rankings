create table region
(
    name   text not null
        primary key,
    region text
);

alter table region
    owner to demo2;

