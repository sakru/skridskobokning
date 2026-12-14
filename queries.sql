USE skridskobokning;

SELECT b.booking_id, c.customer_name, b.rental_date, l.size, l.quantity
FROM bookings AS b
JOIN customers AS c ON c.customer_id = b.customer_id
JOIN booking_lines AS l ON l.booking_id = b.booking_id
WHERE b.booking_id = 3
ORDER BY l.size;

SELECT b.booking_id, c.customer_name, b.rental_date, l.size, l.quantity
FROM bookings AS b
JOIN customers AS c ON c.customer_id = b.customer_id
JOIN booking_lines AS l ON l.booking_id = b.booking_id
WHERE c.customer_name LIKE '%an%'
ORDER BY b.rental_date, b.booking_id, l.size;
