import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="IRONman1234!",
        database="vela_clothes"
    )

    print("Connected!")

    cursor = conn.cursor()
    cursor.execute("SELECT 1")
    print(cursor.fetchone())

    cursor.close()
    conn.close()

except mysql.connector.Error as err:
    print(err)