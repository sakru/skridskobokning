from datetime import date
from getpass import getpass

import mysql.connector
from mysql.connector import Error


def show_rows(cursor, headings):
    rows = cursor.fetchall()
    if not rows:
        print("Inga rader hittades.")
        return
    print(*headings, sep=" | ")
    for row in rows:
        print(*row, sep=" | ")


def create_booking(connection, cursor):
    cursor.execute("SELECT customer_id, customer_name FROM customers ORDER BY customer_id")
    show_rows(cursor, ("Kund-ID", "Kundnamn"))
    customer_id = int(input("Kundens ID: "))
    rental_date = date.fromisoformat(input("Datum (ÅÅÅÅ-MM-DD): ").strip())

    cursor.execute("SELECT size FROM skate_sizes ORDER BY size")
    sizes = [str(row[0]) for row in cursor.fetchall()]
    print("Storlekar:", ", ".join(sizes))

    entries = input("Storlek:antal, till exempel 42:1 32:1: ").split()
    if not entries:
        raise ValueError("Ange minst en storlek.")
    booking_lines = []
    for entry in entries:
        size, quantity = entry.split(":")
        booking_lines.append((int(size), int(quantity)))

    connection.start_transaction()
    try:
        cursor.execute(
            "INSERT INTO bookings (customer_id, rental_date) VALUES (%s, %s)",
            (customer_id, rental_date),
        )
        booking_id = cursor.lastrowid
        for size, quantity in booking_lines:
            cursor.execute(
                "INSERT INTO booking_lines (booking_id, size, quantity) VALUES (%s, %s, %s)",
                (booking_id, size, quantity),
            )
        connection.commit()
    except Error:
        connection.rollback()
        raise
    print(f"Bokning {booking_id} sparad.")


def search_bookings(cursor):
    name = input("Sök på namn (Enter visar alla): ").strip()
    cursor.execute(
        """SELECT b.booking_id, c.customer_name, b.rental_date, l.size, l.quantity
           FROM bookings AS b
           JOIN customers AS c ON c.customer_id = b.customer_id
           JOIN booking_lines AS l ON l.booking_id = b.booking_id
           WHERE c.customer_name LIKE %s
           ORDER BY b.rental_date, b.booking_id, l.size""",
        (f"%{name}%",),
    )
    show_rows(cursor, ("Boknings-ID", "Kundnamn", "Datum", "Storlek", "Antal par"))


def menu(connection, cursor):
    while True:
        print("\n1. Ny bokning  2. Sök bokningar  0. Avsluta")
        choice = input("Välj: ").strip()
        if choice == "0":
            return

        try:
            if choice == "1":
                create_booking(connection, cursor)
            elif choice == "2":
                search_bookings(cursor)
            else:
                print("Välj ett nummer från menyn.")
        except ValueError:
            print("Felaktig inmatning. Kontrollera värdet och försök igen.")
        except Error as error:
            print(f"Databasfel {error.errno}. Kontrollera ID, storlek och antal.")


def main():
    try:
        user = input("MySQL-användare: ").strip()
        password = getpass("Lösenord: ")
        with mysql.connector.connect(
            host="127.0.0.1",
            user=user,
            password=password,
            database="skridskobokning",
            autocommit=True,
        ) as connection:
            with connection.cursor() as cursor:
                menu(connection, cursor)
    except (EOFError, KeyboardInterrupt):
        print("\nAvslutar.")
    except Error as error:
        print(f"Kunde inte använda MySQL (fel {error.errno}). Kontrollera servern och lösenordet.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
