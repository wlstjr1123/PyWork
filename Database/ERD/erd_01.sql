
CREATE TABLE professor
(
  profno INT         NOT NULL AUTO_INCREMENT,
  name   VARCHAR(10) NOT NULL,
  PRIMARY KEY (profno)
) COMMENT '교수님';

CREATE TABLE register
(
  studno INT NOT NULL,
  subno  INT NOT NULL,
  PRIMARY KEY (studno, subno)
) COMMENT '수강';

CREATE TABLE student
(
  studno INT         NOT NULL AUTO_INCREMENT,
  name   VARCHAR(10) NOT NULL COMMENT '학생이름',
  profno INT         NOT NULL,
  PRIMARY KEY (studno)
) COMMENT '학생';

CREATE TABLE subject
(
  subno  INT         NOT NULL AUTO_INCREMENT,
  name   VARCHAR(10) NOT NULL COMMENT '과목명',
  profno INT         NOT NULL,
  PRIMARY KEY (subno)
) COMMENT '과목';

ALTER TABLE student
  ADD CONSTRAINT FK_professor_TO_student
    FOREIGN KEY (profno)
    REFERENCES professor (profno);

ALTER TABLE register
  ADD CONSTRAINT FK_student_TO_register
    FOREIGN KEY (studno)
    REFERENCES student (studno);

ALTER TABLE register
  ADD CONSTRAINT FK_subject_TO_register
    FOREIGN KEY (subno)
    REFERENCES subject (subno);

ALTER TABLE subject
  ADD CONSTRAINT FK_professor_TO_subject
    FOREIGN KEY (profno)
    REFERENCES professor (profno);
