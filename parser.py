import re
import pandas as pd
from datetime import datetime


def parse_chat(file_path):

    # Pattern for new WhatsApp message
    pattern = r'^(\d{2}/\d{2}/\d{2}), (\d{1,2}:\d{2} ?[AaPp][Mm]) - (.*?): (.*)'

    messages = []

    current_message = None

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip().replace("\u202f", " ")
            line = line.replace("\u202f", " ")

            match = re.match(pattern, line)

            if match:
                if current_message:
                    messages.append(current_message)

                sql_date, sql_time = convert_datetime(match.group(1), match.group(2))

                current_message = {
                    "Date": sql_date,
                    "Time": sql_time,
                    "Sender": match.group(3),
                    "Message": match.group(4)
                }
            else:
                # Multi-line message
                if current_message:
                    current_message["Message"] += "\n" + line

    if current_message:
        messages.append(current_message)

    return pd.DataFrame(messages)

# changing the data format

def convert_datetime(date_str, time_str):
    time_str = time_str.replace("\u202f", " ").upper()
    datetime_str = f"{date_str} {time_str}"
    
    print("Date :", repr(date_str))
    print("Time :", repr(time_str))
    print("Combined :", repr(datetime_str))
    dt = datetime.strptime(datetime_str,"%d/%m/%y %I:%M %p")
    return dt.strftime("%Y-%m-%d"), dt.strftime("%H:%M:%S")
# -----------------------------

if __name__ == "__main__":

    df = parse_chat("data/bb.txt")

    print(df.head())

    print()

    print("Total Messages :", len(df))