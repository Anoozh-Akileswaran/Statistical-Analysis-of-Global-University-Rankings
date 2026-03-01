create table symbols
(
    name text not null
        primary key,
    code text,
    logo text
);

alter table symbols
    owner to demo2;

