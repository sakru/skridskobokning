USE skridskobokning;
START TRANSACTION;

INSERT INTO customers (customer_id, customer_name)
VALUES (1, 'Erik Lind'), (2, 'Johan Berg'), (3, 'Anders Holm');

INSERT INTO skate_sizes (size)
VALUES (32), (33), (38), (40), (42), (43);

INSERT INTO bookings (booking_id, customer_id, rental_date)
VALUES (1, 1, '2027-01-16'),
       (2, 2, '2027-01-16'),
       (3, 3, '2027-01-16'),
       (4, 1, '2027-01-17');

INSERT INTO booking_lines (booking_id, size, quantity)
VALUES (1, 42, 1),
       (2, 32, 1), (2, 43, 1),
       (3, 33, 1), (3, 38, 1), (3, 42, 1),
       (4, 42, 1);

COMMIT;
