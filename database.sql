CREATE DATABASE IF NOT EXISTS ttbuoi3;
USE ttbuoi3;
CREATE TABLE IF NOT EXISTS accounts (
  id int AUTO_INCREMENT PRIMARY KEY,
  username varchar(100) NOT NULL,
  password varchar(100) NOT NULL,
  email varchar(100),
  ho_va_ten varchar(100),
  birthday varchar(100)
);

ALTER DATABASE ttbuoi3 CHARACTER SET utf8;
ALTER TABLE accounts CONVERT TO CHARACTER SET utf8;

TRUNCATE TABLE accounts;

SELECT * FROM accounts;