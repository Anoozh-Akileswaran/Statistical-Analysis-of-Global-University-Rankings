create table student_information
(
    name                      text    not null,
    time                      integer not null,
    ranking_type              text,
    stats_number_students     text,
    stats_student_staff_ratio text,
    stats_pc_intl_students    text,
    stats_female_male_ratio   text,
    stats_proportion_of_isr   text,
    primary key (name, time)
);

alter table student_information
    owner to demo2;

