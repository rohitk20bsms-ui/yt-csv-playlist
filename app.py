import tkinter as tk
from tkinter import messagebox

from yt_metadata import fetch_metadata
from playlist_manager import add_song_to_csv, load_playlist
from player import play_playlist


def add_song():
    url = entry.get().strip()

    if not url:
        messagebox.showerror("Error", "Please enter a YouTube link")
        return

    try:
        song_data = fetch_metadata(url)
        add_song_to_csv(song_data)
        status.set(f"Added: {song_data['Song Name']}")
        entry.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def play_songs():
    playlist = load_playlist()
    play_playlist(playlist)


# ---- GUI ----

root = tk.Tk()
root.title("YT CSV Playlist")
root.geometry("420x220")
root.resizable(False, False)

tk.Label(root, text="YouTube Link:").pack(pady=5)

entry = tk.Entry(root, width=50)
entry.pack()

tk.Button(root, text="Add to Playlist", command=add_song).pack(pady=5)
tk.Button(root, text="Play Playlist", command=play_songs).pack(pady=5)

status = tk.StringVar()
tk.Label(root, textvariable=status, fg="green").pack(pady=10)

root.mainloop()
