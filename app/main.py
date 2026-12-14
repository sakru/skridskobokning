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


def show_booking(cursor):
    booking_id = int(input("Bokningens ID: "))
    cursor.execute(
        """SELECT b.booking_id, c.customer_name, b.rental_date, l.size, l.quantity
           FROM bookings AS b
           JOIN customers AS c ON c.customer_id = b.customer_id
           JOIN booking_lines AS l ON l.booking_id = b.booking_id
           WHERE b.booking_id = %s
           ORDER BY l.size""",
        (booking_id,),
    )
    show_rows(cursor, ("Boknings-ID", "Kundnamn", "Datum", "Storlek", "Antal par"))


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
        print("\n1. Visa bokning  2. Sök bokningar  0. Avsluta")
        choice = input("Välj: ").strip()
        if choice == "0":
            return

        try:
            if choice == "1":
                show_booking(cursor)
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
