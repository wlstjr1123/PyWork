-- 사용할 스키마 선택 (필요하면 변경)
-- USE carebridge;

-- 1. 기본 마스터 테이블들 ---------------------------------------------------

CREATE TABLE users
(
  user_id         INT          NOT NULL AUTO_INCREMENT COMMENT '회원의 고유 식별자(PK)',
  username        VARCHAR(50)  NOT NULL COMMENT '아이디',
  password        VARCHAR(255) NOT NULL COMMENT '비밀번호',
  name            VARCHAR(100) NOT NULL COMMENT '이름',
  gender          CHAR(1)      NOT NULL COMMENT '성별(M/W)',
  phone           VARCHAR(20)  NOT NULL COMMENT '전화번호',
  email           VARCHAR(100) NOT NULL COMMENT '이메일',
  resident_reg_no VARCHAR(20)  NOT NULL COMMENT '주민번호',
  mail_confirm    CHAR(1)      NOT NULL COMMENT '광고성여부(Y/N)',
  address         VARCHAR(255) NOT NULL COMMENT '주소',
  provider        ENUM('kakao','naver','local') NOT NULL DEFAULT 'local' COMMENT 'kakao, naver, local 로 분기',
  provider_id     VARCHAR(200) NULL     COMMENT '카카오/네이버 고유 ID (sub)',
  provider_email  VARCHAR(200) NULL     COMMENT '소셜에서 제공한 이메일',
  role            ENUM('ADMIN','NURSE','DOCTOR','USER') NOT NULL COMMENT '관리자/간호사/의사/사용자 분기',
  withdrawal      ENUM('0','1') NOT NULL DEFAULT '0' COMMENT '0:회원, 1: 탈퇴',
  created_at      DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '생성날짜',
  PRIMARY KEY (user_id),
  CONSTRAINT UQ_username UNIQUE (username)
) COMMENT '사용자 테이블';


CREATE TABLE hospital
(
  hos_id       INT          NOT NULL AUTO_INCREMENT COMMENT '병원 고유 식별자(PK)',
  hpid         VARCHAR(20)  NOT NULL COMMENT '공공데이터 병원 코드',
  name         VARCHAR(100) NOT NULL COMMENT '병원명',
  address      VARCHAR(255) NOT NULL COMMENT '병원 주소',
  lat          DOUBLE       NULL     COMMENT '위도',
  lng          DOUBLE       NULL     COMMENT '경도',
  rating       TINYINT      NOT NULL COMMENT '별점',
  created_at   TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'DB 저장 시간',
  hos_name     VARCHAR(50)  NOT NULL COMMENT '병원 공용 아이디',
  hos_password VARCHAR(255) NOT NULL COMMENT '병원 공용 아이디의 비번',
  PRIMARY KEY (hos_id),
  CONSTRAINT UQ_hpid_hospital UNIQUE (hpid)
) COMMENT '병원 기본 정보';


CREATE TABLE department
(
  dep_id   INT          NOT NULL AUTO_INCREMENT COMMENT '진료과의 고유 식별자(PK)',
  dep_name VARCHAR(255) NOT NULL COMMENT '과 이름',
  dep_code VARCHAR(10)  NOT NULL COMMENT '진료과 코드',
  PRIMARY KEY (dep_id)
) COMMENT '진료과';


CREATE TABLE dim_disease
(
  disease_code   VARCHAR(50)  NOT NULL COMMENT '질병코드',
  disease_name   VARCHAR(100) NOT NULL COMMENT '질병이름',
  icd_group_name VARCHAR(50)  NULL     COMMENT '질병 분류(카테고리)',
  ai_summary     TEXT         NULL     COMMENT 'AI가 생성한 설명',
  ai_updated_at  DATETIME     NULL     COMMENT '마지막 생성/수정 일',
  PRIMARY KEY (disease_code)
) COMMENT '질병 설명 테이블';


-- 2. 응급실 관련 테이블 ------------------------------------------------------

CREATE TABLE er_info
(
  er_id      INT          NOT NULL AUTO_INCREMENT COMMENT '응급실 병원 고유 식별자(PK)',
  hpid       VARCHAR(20)  NOT NULL COMMENT '응급실 코드',
  er_name    VARCHAR(100) NOT NULL COMMENT '응급실명',
  er_address VARCHAR(255) NOT NULL COMMENT '응급실 주소',
  er_sido    VARCHAR(30)  NOT NULL COMMENT '시/도',
  er_sigungu VARCHAR(30)  NOT NULL COMMENT '시/군/구',
  er_lat     DOUBLE       NULL     COMMENT '위도',
  er_lng     DOUBLE       NULL     COMMENT '경도',
  PRIMARY KEY (er_id),
  CONSTRAINT UQ_hpid_er_info UNIQUE (hpid)
) COMMENT '응급실 병원 기본 정보';


CREATE TABLE er_status
(
  status_id                   INT         NOT NULL AUTO_INCREMENT COMMENT '응급실 상태 스냅샷 고유 식별자(PK)',
  er_id                       INT         NOT NULL COMMENT '응급실 병원 고유 식별자(FK)',
  hpid                        VARCHAR(20) NOT NULL COMMENT '응급실 코드',
  hvdate                      DATETIME    NOT NULL COMMENT 'API 기준 시간(입력일시)',
  update_at                   TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'DB UPDATE 시각',
  er_general_available        INT         NULL     COMMENT '응급실 일반 가용',
  er_general_total            INT         NULL     COMMENT '응급실 일반 총',
  er_child_available          INT         NULL     COMMENT '소아 응급실 가용',
  er_child_total              INT         NULL     COMMENT '소아 응급실 총',
  birth_available             INT         NULL     COMMENT '분만실 가용',
  birth_total                 INT         NULL     COMMENT '분만실 총',
  negative_pressure_available INT         NULL     COMMENT '음압격리 가용',
  negative_pressure_total     INT         NULL     COMMENT '음압격리 총',
  isolation_available         INT         NULL     COMMENT '일반격리 가용',
  isolation_total             INT         NULL     COMMENT '일반격리 총',
  cohort_available            INT         NULL     COMMENT '코호트 격리 가용',
  cohort_total                INT         NULL     COMMENT '코호트 격리 총',
  has_ct                      BOOLEAN     NULL     COMMENT 'CT 장비 여부',
  has_mri                     BOOLEAN     NULL     COMMENT 'MRI 장비 여부',
  has_ventilator              BOOLEAN     NULL     COMMENT '인공호흡기 가용 여부',
  has_angio                   BOOLEAN     NULL     COMMENT 'Angio 장비 여부',
  PRIMARY KEY (status_id),
  CONSTRAINT FK_er_info_TO_er_status
    FOREIGN KEY (er_id) REFERENCES er_info (er_id)
) COMMENT '응급실 실시간';


CREATE TABLE er_message
(
  msg_id     INT          NOT NULL AUTO_INCREMENT COMMENT '응급실 메세지 고유 식별자',
  status_id  INT          NOT NULL COMMENT '응급실 상태 스냅샷 고유 식별자(FK)',
  type_code  ENUM('MKioskTy1','MKioskTy2','MKioskTy3','MKioskTy4','MKioskTy5','MKioskTy6','MKioskTy7') NULL COMMENT 'MKioskTy1~7',
  message    TEXT         NULL     COMMENT 'API 텍스트 정보 원문 저장',
  updated_at DATETIME     NULL     COMMENT '메시지 최신 업데이트 기준 시간',
  PRIMARY KEY (msg_id),
  CONSTRAINT FK_er_status_TO_er_message
    FOREIGN KEY (status_id) REFERENCES er_status (status_id)
) COMMENT '응급실 메세지 조회';


CREATE TABLE er_status_staging
(
  hos_id         VARCHAR(20) NOT NULL COMMENT '병원 코드',
  hvdate         DATETIME    NULL     COMMENT 'API 기준 시간(입력일시)',
  hv31           INT         NOT NULL COMMENT '응급실 일반 총 병상 수',
  hv36           INT         NULL     COMMENT '응급실 일반 가용 병상',
  hv7            INT         NULL     COMMENT '소아 응급실 총',
  hv5            INT         NULL     COMMENT '소아 응급실 가용',
  hv11           INT         NULL     COMMENT '분만실 총',
  hv10           INT         NULL     COMMENT '분만실 가용',
  hvs03          INT         NULL     COMMENT '일반/격리 병상 기준',
  hvs04          INT         NULL,
  hvs05          INT         NULL,
  hvs06          INT         NULL,
  hvs07          INT         NULL,
  hwventisoayn   BOOLEAN     NULL     COMMENT '인공호흡기 격리 여부',
  hwventiayn     BOOLEAN     NULL     COMMENT '인공호흡기 일반 여부',
  hvctayn        BOOLEAN     NULL     COMMENT 'CT 가능 여부',
  hvmriayn       BOOLEAN     NULL     COMMENT 'MRI 가능 여부',
  hvangioayn     BOOLEAN     NULL     COMMENT 'Angio 가능 여부',
  has_ventilator BOOLEAN     NULL     COMMENT '인공호흡기 여부',
  CONSTRAINT UQ_hosid_hvdate UNIQUE (hos_id, hvdate)
) COMMENT '스테이징(저장)용';


-- 3. 의사/진료/예약 관련 ------------------------------------------------------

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


CREATE TABLE medical_record
(
  medical_record_id INT         NOT NULL AUTO_INCREMENT COMMENT '진료 기록의 고유 식별자 (primary key)',
  record_type       VARCHAR(50) NOT NULL COMMENT '기록 유형 (e.g., progress_note, h&p, consult_note)',
  ptnt_div_cd       ENUM(I,O,E) NOT NULL COMMENT '환자 분류 (I: 입원, O: 외래, E: 응급)',
  record_datetime   DATETIME    NOT NULL COMMENT '기록 작성 시점',
  record_content    TEXT        NULL     COMMENT '진료 기록의 실제 내용 (주로 텍스트)',
  subjective        TEXT        NULL     COMMENT 'S(주관적 자료)',
  objective         TEXT        NULL     COMMENT 'O(객관적 자료)',
  assessment        TEXT        NULL     COMMENT 'A(평가)',
  plan              TEXT        NULL     COMMENT 'P(계획)',
  doctor_id         INT         NOT NULL COMMENT '의사의 고유 식별자(PK)',
  user_id           INT         NOT NULL COMMENT '회원의 고유 식별자(PK)',
  hos_id            INT         NOT NULL COMMENT '병원 고유 식별자(PK)',
  PRIMARY KEY (medical_record_id),
  CONSTRAINT FK_doctors_TO_medical_record
    FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id),
  CONSTRAINT FK_users_TO_medical_record
    FOREIGN KEY (user_id) REFERENCES users (user_id),
  CONSTRAINT FK_hospital_TO_medical_record
    FOREIGN KEY (hos_id) REFERENCES hospital (hos_id)
) COMMENT '진료기록';


CREATE TABLE time_slots
(
  slot_id    INT      NOT NULL AUTO_INCREMENT COMMENT '예약시간대 고유 식별자(PK)',
  slot_date  DATE     NOT NULL COMMENT '시간대 날짜',
  start_time TIME     NOT NULL COMMENT '시간대 시작 시간',
  end_time   TIME     NOT NULL COMMENT '시간대 끝 시간',
  status     ENUM('OPEN','CLOSED') NULL DEFAULT 'OPEN' COMMENT '예약 가능/불가능 분기',
  capacity   INT      NULL     DEFAULT 1 COMMENT '동시 수용 가능 인원',
  created_at DATETIME NULL     DEFAULT CURRENT_TIMESTAMP COMMENT '생성시간',
  doctor_id  INT      NOT NULL COMMENT '의사의 고유 식별자(PK)',
  PRIMARY KEY (slot_id),
  CONSTRAINT FK_doctors_TO_time_slots
    FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id)
) COMMENT '예약시간대 테이블';


CREATE TABLE reservations
(
  reservation_id INT      NOT NULL AUTO_INCREMENT COMMENT '예약 고유 식별자(PK)',
  reserved_at    DATETIME NOT NULL COMMENT '예약날짜/시간',
  reserved_end   DATETIME NOT NULL COMMENT '예약 끝나는 날짜/시간',
  slot_type      INT      NULL     COMMENT '스케줄 유형(진료,상담)',
  created_at     DATETIME NULL     DEFAULT CURRENT_TIMESTAMP COMMENT '생성시간',
  notes          TEXT     NULL     COMMENT '메모(증상, 요청사항)',
  user_id        INT      NOT NULL COMMENT '회원의 고유 식별자(PK)',
  slot_id        INT      NOT NULL COMMENT '예약시간대 고유 식별자(PK)',
  PRIMARY KEY (reservation_id),
  CONSTRAINT FK_users_TO_reservations
    FOREIGN KEY (user_id) REFERENCES users (user_id),
  CONSTRAINT FK_time_slots_TO_reservations
    FOREIGN KEY (slot_id) REFERENCES time_slots (slot_id)
) COMMENT '예약 테이블';


CREATE TABLE treatment_procedures
(
  treatment_id        INT                                 NOT NULL AUTO_INCREMENT COMMENT '치료/처치 기록의 고유 식별자 (primary key)',
  procedure_code      VARCHAR(50)                         NULL     COMMENT '시술/처치 항목의 표준 코드 (예: kcd, snomed)',
  procedure_name      VARCHAR(255)                        NULL     COMMENT '시술/처치 항목 명칭',
  execution_datetime  DATETIME                            NULL     COMMENT '치료/처치 시작 시각',
  completion_datetime DATETIME                            NULL     COMMENT '치료/처치 완료 시각',
  status              ENUM(PENDING,IN_PROGRESS,COMPLETED) NOT NULL COMMENT '처치 진행 상태',
  treatment_site      VARCHAR(100)                        NULL     COMMENT '시술/처치 부위 (예: right arm, left leg)',
  result_notes        TEXT                                NULL     COMMENT '치료/처치 과정 중 발생한 특이사항 또는 간략한 결과',
  medical_record_id   INT                                 NOT NULL COMMENT '진료 기록의 고유 식별자 (primary key)',
  PRIMARY KEY (treatment_id),
  CONSTRAINT FK_medical_record_TO_treatment_procedures
    FOREIGN KEY (medical_record_id) REFERENCES medical_record (medical_record_id)
) COMMENT '치료기록';


-- 4. 검사/처방/약 관련 -------------------------------------------------------

CREATE TABLE lab_data
(
  lab_id   INT         NOT NULL AUTO_INCREMENT COMMENT '검사항목식별자',
  lab_code VARCHAR(20) NOT NULL COMMENT '검사항목코드',
  lab_name VARCHAR(50) NOT NULL COMMENT '검사항목명',
  PRIMARY KEY (lab_id)
) COMMENT '검사항목';


CREATE TABLE lab_orders
(
  lab_order_id      INT                             NOT NULL AUTO_INCREMENT COMMENT '검사 오더의 고유 식별자',
  order_datetime    DATETIME                        NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '검사 오더가 시스템에 입력된 시점',
  status            ENUM(PENDING,SAMPLED,COMPLETED) NOT NULL COMMENT '검사 진행 상태',
  status_datetime   DATETIME                        NULL     COMMENT '진행 상태 변경 시간',
  requisition_note  TEXT                            NULL     COMMENT '검사에 대한 의사의 추가 요청/특이사항 메모',
  is_urgent         BOOLEAN                         NOT NULL COMMENT '응급(STAT) 검사 여부 (TRUE/FALSE)',
  lab_cd            VARCHAR(10)                     NULL     COMMENT '검사 항목 코드',
  lab_nm            VARCHAR(100)                    NULL     COMMENT '검사 항목명',
  specimen_cd       VARCHAR(20)                     NULL     COMMENT '검체 유형 코드 (예: BLD: 혈액, URN: 소변)',
  medical_record_id INT                             NOT NULL COMMENT '진료 기록의 고유 식별자 (primary key)',
  PRIMARY KEY (lab_order_id),
  CONSTRAINT FK_medical_record_TO_lab_orders
    FOREIGN KEY (medical_record_id) REFERENCES medical_record (medical_record_id)
) COMMENT '검사테이블';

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

CREATE TABLE medicine_orders
(
  order_id          INT      NOT NULL AUTO_INCREMENT COMMENT '오더의 고유 식별자 (Primary Key)',
  order_datetime    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '오더가 시스템에 입력된 시점',
  start_datetime    DATETIME NULL     DEFAULT CURRENT_TIMESTAMP COMMENT '오더의 적용 시작 시점',
  stop_datetime     DATETIME NULL     COMMENT '오더의 적용 종료 시점 또는 취소 시점',
  notes             TEXT     NULL     COMMENT '의사의 추가 지시 사항 또는 특이 사항',
  medical_record_id INT      NOT NULL COMMENT '진료 기록의 고유 식별자 (primary key)',
  PRIMARY KEY (order_id),
  CONSTRAINT FK_medical_record_TO_medicine_orders
    FOREIGN KEY (medical_record_id) REFERENCES medical_record (medical_record_id)
) COMMENT '처방 테이블';


CREATE TABLE medicine_data
(
  md_id      INT         NOT NULL AUTO_INCREMENT COMMENT '처방 약품정보 식별자',
  order_code VARCHAR(50) NOT NULL COMMENT '처방 항목의 표준화된 코드 (약품코드, 검사코드 등)',
  order_name VARCHAR(50) NOT NULL COMMENT '처방 항목의 명칭',
  dose       VARCHAR(50) NOT NULL COMMENT '용량',
  frequency  VARCHAR(50) NOT NULL COMMENT '투약빈도',
  order_id   INT         NOT NULL COMMENT '오더의 고유 식별자 (Primary Key)',
  PRIMARY KEY (md_id),
  CONSTRAINT FK_medicine_orders_TO_medicine_data
    FOREIGN KEY (order_id) REFERENCES medicine_orders (order_id)
) COMMENT '처방 약품정보';


-- 5. 질병 통계 / 리뷰 / 즐겨찾기 / 게시판 -----------------------------------

CREATE TABLE infectious_stat
(
  infectious_id INT          NOT NULL AUTO_INCREMENT COMMENT '질병 테이블 고유 식별자(PK)',
  disease_code  VARCHAR(50)  NOT NULL COMMENT '질병코드',
  disease_name  VARCHAR(100) NOT NULL COMMENT '질병이름',
  stat_date     DATE         NOT NULL COMMENT '날짜(일단위)',
  dim_type      ENUM('GENDER','AGE','REGION') NOT NULL COMMENT '통계 구분 (GENDER, AGE, REGION)',
  dim_code      VARCHAR(20)  NOT NULL COMMENT '축 통계 코드',
  dim_label     VARCHAR(50)  NOT NULL COMMENT '축 통계 이름',
  result_val    INT          NOT NULL COMMENT '발생 건수',
  ptnt_val      INT          NULL     COMMENT '환자값',
  dbtptnt_val   INT          NULL     COMMENT '의사-환자',
  holder_val    INT          NULL     COMMENT '병원체 보유자 값',
  created_at    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '생성날짜',
  updated_at    DATETIME     NULL     DEFAULT CURRENT_TIMESTAMP COMMENT '수정날짜',
  PRIMARY KEY (infectious_id),
  CONSTRAINT FK_dim_disease_TO_infectious_stat
    FOREIGN KEY (disease_code) REFERENCES dim_disease (disease_code)
) COMMENT '질병 테이블';


CREATE TABLE ai_review
(
  rev_id         INT      NOT NULL AUTO_INCREMENT COMMENT '응급병원 리뷰 고유 식별자(PK)',
  summary        TEXT     NOT NULL COMMENT 'AI 요약 결과',
  positive_ratio FLOAT    NULL     COMMENT '긍정 비율 0~1',
  negative_ratio FLOAT    NULL     COMMENT '부정 비율 0~1',
  last_updated   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '마지막 업데이트',
  er_id          INT      NULL     COMMENT '응급병원 고유 식별자(FK)',
  PRIMARY KEY (rev_id),
  CONSTRAINT FK_er_info_TO_ai_review
    FOREIGN KEY (er_id) REFERENCES er_info (er_id)
) COMMENT '리뷰테이블';


CREATE TABLE user_favorite
(
  fav_id     INT       NOT NULL AUTO_INCREMENT COMMENT '병원 즐겨찾기 고유 식별자(PK)',
  memo       TEXT      NULL     COMMENT '메모',
  created_at TIMESTAMP NULL     DEFAULT CURRENT_TIMESTAMP COMMENT 'DB 저장 시간',
  er_id      INT       NULL     COMMENT '응급병원 고유 식별자(FK)',
  hos_id     INT       NULL     COMMENT '병원 고유 식별자(FK)',
  user_id    INT       NOT NULL COMMENT '회원의 고유 식별자(PK)',
  PRIMARY KEY (fav_id),
  CONSTRAINT FK_er_info_TO_user_favorite
    FOREIGN KEY (er_id) REFERENCES er_info (er_id),
  CONSTRAINT FK_hospital_TO_user_favorite
    FOREIGN KEY (hos_id) REFERENCES hospital (hos_id),
  CONSTRAINT FK_users_TO_user_favorite
    FOREIGN KEY (user_id) REFERENCES users (user_id)
) COMMENT '즐겨찾기 테이블';


CREATE TABLE qna
(
  qna_id     INT          NOT NULL AUTO_INCREMENT COMMENT '게시판의 고유 식별자(PK)',
  title      VARCHAR(255) NOT NULL COMMENT '게시글 제목',
  content    TEXT         NOT NULL COMMENT '내용',
  reply      TEXT         NULL     COMMENT '답변',
  created_at DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '작성 날짜',
  privacy    ENUM('PUBLIC','PRIVATE') NOT NULL DEFAULT 'PUBLIC' COMMENT '공개/비공개 분기',
  user_id    INT          NOT NULL COMMENT '회원의 고유 식별자(PK)',
  PRIMARY KEY (qna_id),
  CONSTRAINT FK_users_TO_qna
    FOREIGN KEY (user_id) REFERENCES users (user_id)
) COMMENT 'QnA 테이블';

