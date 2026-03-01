create table located_in
(
    name         text not null,
    region       text,
    ranking_type text not null,
    countryname  text
        references countries,
    primary key (name, ranking_type),
    foreign key (name, ranking_type) references universities
);

alter table located_in
    owner to demo2;

