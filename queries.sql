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
ORDER BY rental_date, booking_id, size;
