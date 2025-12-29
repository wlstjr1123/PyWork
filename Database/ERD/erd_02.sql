
CREATE TABLE attend_class
(
  studno    INT NOT NULL COMMENT '학번',
  subjectno INT NOT NULL COMMENT '강좌번호'
) COMMENT '수강';

CREATE TABLE professor
(
  profno    INT         NOT NULL AUTO_INCREMENT COMMENT '교수번호',
  jumin     VARCHAR(14) NOT NULL COMMENT '주민번호',
  address   VARCHAR(30) NULL     COMMENT '주소',
  name      VARCHAR(10) NOT NULL COMMENT '이름',
  position  VARCHAR(10) NULL     COMMENT '직위',
  phone_num VARCHAR(20) NULL     COMMENT '전화번호',
  hiredate  DATE        NOT NULL COMMENT '임용연도',
  studyno   INT         NOT NULL COMMENT '학과번호',
  PRIMARY KEY (profno)
) COMMENT '교수';

CREATE TABLE student
(
  studno    INT         NOT NULL AUTO_INCREMENT COMMENT '학번',
  jumin     VARCHAR(14) NOT NULL COMMENT '주민번호',
  name      VARCHAR(10) NOT NULL COMMENT '이름',
  grade     INT         NULL     COMMENT '학년',
  phone_num VARCHAR(20) NULL     COMMENT '전화번호',
  address   VARCHAR(30) NULL     COMMENT '주소',
  studyno   INT         NOT NULL COMMENT '학과번호',
  PRIMARY KEY (studno)
) COMMENT '학생';

CREATE TABLE study
(
  studyno  INT         NOT NULL AUTO_INCREMENT COMMENT '학과번호',
  tell_num VARCHAR(20) NULL     COMMENT '전화번호',
  office   VARCHAR(20) NULL     COMMENT '사무실',
  name     VARCHAR(20) NOT NULL COMMENT '학과명',
  PRIMARY KEY (studyno)
) COMMENT ' 학과';

CREATE TABLE subject
(
  subjectno INT         NOT NULL AUTO_INCREMENT COMMENT '강좌번호',
  name      VARCHAR(20) NULL     COMMENT '강좌명',
  score     INT         NULL     COMMENT '학점수',
  personnel INT         NULL     COMMENT '수강인원',
  room      VARCHAR(20) NULL     COMMENT '강의실',
  date      DATE        NULL     COMMENT '연도',
  profno    INT         NOT NULL COMMENT '교수번호',
  PRIMARY KEY (subjectno)
) COMMENT '강좌';

ALTER TABLE student
  ADD CONSTRAINT FK_study_TO_student
    FOREIGN KEY (studyno)
    REFERENCES study (studyno);

ALTER TABLE professor
  ADD CONSTRAINT FK_study_TO_professor
    FOREIGN KEY (studyno)
    REFERENCES study (studyno);

ALTER TABLE subject
  ADD CONSTRAINT FK_professor_TO_subject
    FOREIGN KEY (profno)
    REFERENCES professor (profno);

ALTER TABLE attend_class
  ADD CONSTRAINT FK_student_TO_attend_class
    FOREIGN KEY (studno)
    REFERENCES student (studno);

ALTER TABLE attend_class
  ADD CONSTRAINT FK_subject_TO_attend_class
    FOREIGN KEY (subjectno)
    REFERENCES subject (subjectno);
