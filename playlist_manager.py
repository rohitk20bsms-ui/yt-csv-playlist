import csv
import os
from config import CSV_FILE, CSV_HEADERS


def initialise_csv():
    # Create the CSV if it doesn't exist
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS)


def add_song_to_csv(song_data):
    initialise_csv()

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
        writer.writerow(song_data)


def load_playlist():
    # Return empty list if CSV not found
    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
