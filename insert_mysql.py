import os

from parser import parse_chat
from db_connection import connect_db


def insert_chat(file_path):

    # Read WhatsApp chat
    df = parse_chat(file_path)

    # Extract chat name from file
    chat_name = os.path.splitext(os.path.basename(file_path))[0]

    conn = connect_db()

    cursor = conn.cursor()

    sql = """
    INSERT INTO messages
    (chat_name, message_date, message_time, sender, message)
    VALUES (%s, %s, %s, %s, %s)
    """

    count = 0

    for _, row in df.iterrows():

        values = (
            chat_name,
            row["Date"],
            row["Time"],
            row["Sender"],
            row["Message"]
        )

        cursor.execute(sql, values)

        count += 1

    conn.commit()

    print(f"✅ {count} messages inserted successfully!")

    cursor.close()
    conn.close()


if __name__ == "__main__":

    insert_chat("data/bb.txt")