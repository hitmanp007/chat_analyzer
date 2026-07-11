import mysql.connector


def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="doc_analyzer"
    )

    return connection


# Test Connection
if __name__ == "__main__":

    conn = connect_db()

    if conn.is_connected():
        print("✅ Connected to MySQL Successfully!")

    conn.close()

    print("🔒 Connection Closed.")