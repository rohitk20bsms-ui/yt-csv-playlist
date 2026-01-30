import time
import webbrowser
from config import DEFAULT_WAIT_TIME


def play_playlist(playlist):
    if not playlist:
        print("Nothing to play.")
        return

    for i, song in enumerate(playlist, start=1):
        print(f"[{i}] Playing: {song['Song Name']}")
        webbrowser.open(song["Link-YT"])

        # Crude wait, but reliable
        time.sleep(DEFAULT_WAIT_TIME)
