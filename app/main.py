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
    page = int(input("Sida (Enter visar sida 1): ") or "1")
    if page < 1:
        raise ValueError("Sidnumret börjar på 1.")

    offset = (page - 1) * 5
    cursor.execute(
        """SELECT booking_id, customer_name, rental_date, size, quantity
           FROM booking_details
           WHERE customer_name LIKE %s
           ORDER BY rental_date, booking_id, size
           LIMIT 5 OFFSET %s""",
        (f"%{name}%", offset),
    )
    show_rows(cursor, ("Boknings-ID", "Kundnamn", "Datum", "Storlek", "Antal par"))


def menu(connection, cursor):
    while True:
        print("\n1. Ny bokning  2. Sök bokningar  3. Ändra datum  4. Avboka")
        print("5. Dagsrapport  6. Ny kund  0. Avsluta")
        choice = input("Välj: ").strip()
        if choice == "0":
            return

        try:
            if choice == "1":
                create_booking(connection, cursor)
            elif choice == "2":
                search_bookings(cursor)
            elif choice == "3":
                booking_id = int(input("Bokningens ID: "))
                rental_date = date.fromisoformat(input("Nytt datum (ÅÅÅÅ-MM-DD): ").strip())
                cursor.execute(
                    "UPDATE bookings SET rental_date = %s WHERE booking_id = %s",
                    (rental_date, booking_id),
                )
                print(f"Ändrade bokningar: {cursor.rowcount}")
            elif choice == "4":
                booking_id = int(input("Bokningens ID: "))
                cursor.execute("DELETE FROM bookings WHERE booking_id = %s", (booking_id,))
                print(f"Avbokade bokningar: {cursor.rowcount}")
            elif choice == "5":
                cursor.execute(
                    """SELECT rental_date, COUNT(DISTINCT booking_id) AS bookings,
                              SUM(quantity) AS pairs
                       FROM booking_details
                       GROUP BY rental_date
                       ORDER BY rental_date"""
                )
                show_rows(cursor, ("Datum", "Bokningar", "Antal par"))
            elif choice == "6":
                name = input("Kundens namn: ").strip()
                if not name or len(name) > 100:
                    raise ValueError("Ange ett namn med 1 till 100 tecken.")
                cursor.execute("INSERT INTO customers (customer_name) VALUES (%s)", (name,))
                print(f"Kund {cursor.lastrowid} sparad.")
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
