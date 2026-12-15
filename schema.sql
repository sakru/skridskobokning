CREATE DATABASE IF NOT EXISTS skridskobokning
    CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE skridskobokning;

CREATE TABLE customers (
    customer_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    CHECK (CHAR_LENGTH(TRIM(customer_name)) > 0)
) ENGINE = InnoDB;

CREATE TABLE bookings (
    booking_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    customer_id INT UNSIGNED NOT NULL,
    rental_date DATE NOT NULL,
    INDEX idx_bookings_rental_date (rental_date),
    FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
        ON DELETE RESTRICT
) ENGINE = InnoDB;

CREATE TABLE skate_sizes (
    size TINYINT UNSIGNED PRIMARY KEY,
    CHECK (size > 0)
) ENGINE = InnoDB;

CREATE TABLE booking_lines (
    booking_id INT UNSIGNED NOT NULL,
    size TINYINT UNSIGNED NOT NULL,
    quantity SMALLINT UNSIGNED NOT NULL,
    PRIMARY KEY (booking_id, size),
    CHECK (quantity > 0),
    FOREIGN KEY (booking_id) REFERENCES bookings (booking_id)
        ON DELETE CASCADE,
    FOREIGN KEY (size) REFERENCES skate_sizes (size)
        ON DELETE RESTRICT
) ENGINE = InnoDB;

CREATE SQL SECURITY INVOKER VIEW booking_details AS
SELECT b.booking_id, c.customer_name, b.rental_date, l.size, l.quantity
FROM bookings AS b
JOIN customers AS c ON c.customer_id = b.customer_id
JOIN booking_lines AS l ON l.booking_id = b.booking_id;
