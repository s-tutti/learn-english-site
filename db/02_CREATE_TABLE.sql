USE learn_english;

CREATE TABLE IF NOT EXISTS execution (
    exec_id	VARCHAR(16) NOT NULL,
    exec_kind VARCHAR(3) NOT NULL,
    exec_status	VARCHAR(20) NOT NULL,
    text_title	VARCHAR(100),
    text_whole	VARCHAR(5000),
    text2speech_generator VARCHAR(15),
    speaker_ja	VARCHAR(30),
    speaker_en	VARCHAR(30),
    ssml	VARCHAR(10000),
    deliverable	LONGBLOB,
    create_datetime TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    update_datetime TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (exec_id)
);

CREATE TABLE IF NOT EXISTS m_lang (
    lang_id VARCHAR(20) NOT NULL,
    disp_prio INT,
    disp_name_ja VARCHAR(20) NOT NULL,
    disp_name_en VARCHAR(20) NOT NULL,
    PRIMARY KEY (lang_id)
);

CREATE TABLE IF NOT EXISTS m_t2s_voices (
    voice_name VARCHAR(50) NOT NULL,
    lang_id VARCHAR(20),
    locale VARCHAR(20),
    disp_prio INT,
    lang_name VARCHAR(50),
    attribute VARCHAR(20),
    PRIMARY KEY (voice_name),
    FOREIGN KEY (lang_id) REFERENCES m_lang(lang_id)
);

CREATE TABLE IF NOT EXISTS sentences_lang_2 (
    sentence_id INT NOT NULL AUTO_INCREMENT,
    lang_id_1 VARCHAR(20),
    sentence_1 VARCHAR(500),
    lang_id_2 VARCHAR(20),
    sentence_2 VARCHAR(500),
    crearte_datetime DATETIME,
    update_datetime DATETIME,
    PRIMARY KEY (sentence_id),
    FOREIGN KEY (lang_id_1) REFERENCES m_lang(lang_id),
    FOREIGN KEY (lang_id_2) REFERENCES m_lang(lang_id)
);

