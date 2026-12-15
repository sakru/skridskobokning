CREATE USER IF NOT EXISTS 'skridskor_app'@'127.0.0.1';
ALTER USER 'skridskor_app'@'127.0.0.1' IDENTIFIED BY '' ACCOUNT UNLOCK;

GRANT SELECT, INSERT ON skridskobokning.customers TO 'skridskor_app'@'127.0.0.1';
GRANT SELECT, INSERT, UPDATE, DELETE ON skridskobokning.bookings TO 'skridskor_app'@'127.0.0.1';
GRANT SELECT, INSERT ON skridskobokning.booking_lines TO 'skridskor_app'@'127.0.0.1';
GRANT SELECT ON skridskobokning.skate_sizes TO 'skridskor_app'@'127.0.0.1';
GRANT SELECT ON skridskobokning.booking_details TO 'skridskor_app'@'127.0.0.1';
