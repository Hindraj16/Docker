import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="host.docker.internal",   # Local DB from Docker
        user="root",
        password="1234",
        database="testdb"
    )


def write_record():
    name = input("Enter name: ")
    email = input("Enter email: ")

    conn = get_connection()
    cur = conn.cursor()

    # create table if not exists
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255),
            email VARCHAR(255)
        )
    """)

    sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
    cur.execute(sql, (name, email))
    conn.commit()

    print("✅ Record inserted successfully!")

    cur.close()
    conn.close()


def read_records():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()

    print("\n--- User Records ---")
    if rows:
        for r in rows:
            print(r)
    else:
        print("No data found")

    cur.close()
    conn.close()


def main():
    while True:
        print("\nChoose Option:")
        print("1 → Read data")
        print("2 → Write data")
        print("0 → Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            read_records()
        elif choice == "2":
            write_record()
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid Option!")


if __name__ == "__main__":
    main()
