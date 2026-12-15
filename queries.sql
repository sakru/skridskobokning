USE skridskobokning;

SELECT b.booking_id, c.customer_name, b.rental_date, l.size, l.quantity
FROM bookings AS b
JOIN customers AS c ON c.customer_id = b.customer_id
JOIN booking_lines AS l ON l.booking_id = b.booking_id
WHERE b.booking_id = 3
ORDER BY l.size;

SELECT booking_id, customer_name, rental_date, size, quantity
FROM booking_details
WHERE customer_name LIKE '%an%'
ORDER BY rental_date, booking_id, size
LIMIT 3 OFFSET 0;

SELECT booking_id, customer_name, rental_date, size, quantity
FROM booking_details
WHERE customer_name LIKE '%an%'
ORDER BY rental_date, booking_id, size
LIMIT 3 OFFSET 3;

SELECT rental_date, COUNT(DISTINCT booking_id) AS bookings,
       SUM(quantity) AS pairs
FROM booking_details
GROUP BY rental_date
ORDER BY rental_date;

START TRANSACTION;

INSERT INTO bookings (customer_id, rental_date) VALUES (1, '2027-01-18');
SET @demo_booking_id = LAST_INSERT_ID();
INSERT INTO booking_lines (booking_id, size, quantity)
VALUES (@demo_booking_id, 42, 2);

SELECT booking_id, customer_name, rental_date, size, quantity
FROM booking_details
WHERE booking_id = @demo_booking_id;

UPDATE bookings
SET rental_date = '2027-01-19'
WHERE booking_id = @demo_booking_id;

SELECT booking_id, customer_name, rental_date, size, quantity
FROM booking_details
WHERE booking_id = @demo_booking_id;

DELETE FROM bookings WHERE booking_id = @demo_booking_id;
ROLLBACK;
