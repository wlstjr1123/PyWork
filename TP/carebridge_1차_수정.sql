

CREATE TABLE doctors
(
  doctor_id     INT           NOT NULL AUTO_INCREMENT COMMENT '의사의 고유 식별자(PK)',
  license_no    VARCHAR(50)   NOT NULL COMMENT '의사면허',
  verified      BOOLEAN       NOT NULL COMMENT '승인여부(TRUE/FALSE)',
  memo          TEXT          NULL     COMMENT '메모 내용',
  profil_url    VARCHAR(255)  NULL     COMMENT '의사프로필'
  hos_id        INT           NOT NULL COMMENT '병원 고유 식별자(PK)',
  user_id       INT           NOT NULL COMMENT '회원의 고유 식별자(PK)',
  dep_id        INT           NOT NULL COMMENT '진료과의 고유 식별자(PK)',
  PRIMARY KEY (doctor_id),
  CONSTRAINT FK_hospital_TO_doctors
    FOREIGN KEY (hos_id) REFERENCES hospital (hos_id),
  CONSTRAINT FK_users_TO_doctors
    FOREIGN KEY (user_id) REFERENCES users (user_id),
  CONSTRAINT FK_department_TO_doctors
    FOREIGN KEY (dep_id) REFERENCES department (dep_id)
) COMMENT '의사 테이블';


CREATE TABLE lab_upload
(
  lab_upload_id     INT                             NOT NULL AUTO_INCREMENT COMMENT '검사 첨부파일 고유 식별자',
  uploadedFile      VARCHAR(255)                    NOT NULL COMMENT '업로된 파일',
  original_name     VARCHAR(255)                    NOT NULL COMMENT '원본 파일 이름',
  datetimeOfUpload  DATETIME                        NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '업로드된 일시',
  lab_order_id      INT                             NOT NULL COMMENT '검사 기록의 고유 식별자 (primary key)',
  PRIMARY KEY (lab_upload_id),
  CONSTRAINT FK_lab_orders_TO_lab_upload
    FOREIGN KEY (lab_order_id) REFERENCES lab_orders (lab_order_id)
) COMMENT '검사기록첨부파일 목록';