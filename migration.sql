USE testdb;

ALTER TABLE `user`
    ADD COLUMN password_hash VARCHAR(255) NULL,
    ADD CONSTRAINT uq_user_email UNIQUE (email);