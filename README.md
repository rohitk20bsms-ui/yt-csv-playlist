# YT CSV Playlist

A tiny Python tool to build and replay YouTube playlists using a simple CSV file.

No accounts.  
No YouTube API.  
No cloud.  

Just links stored in a file that you can edit, version-control, and replay later.

---

## What this does

- Add YouTube videos to a playlist
- Store the playlist as a `.csv` file
- Replay the videos later, one by one, in the same order

The CSV acts as the **source of truth**.

---

## Why this exists

I wanted a way to:
- Keep playlists outside YouTube
- Edit them in Excel / LibreOffice
- Version-control them on GitHub
- Replay them without relying on accounts or recommendations

This tool is intentionally simple and easy to modify.

---

## How it works (high level)

1. You paste a YouTube link
2. The app fetches basic public metadata
3. The song is appended to `playlist.csv`
4. When you click *Play*, videos are opened sequentially in your browser

---

---
## CSV format

The playlist is stored as a standard CSV file:

```csv
Song Name,Artist,Link-YT,Release year
Blinding Lights,The Weeknd,https://www.youtube.com/watch?v=4NRXx6U8ABQ,2019
```

---

## (Optional) Virtual environment

This project can be run directly with Python.  
If you prefer keeping dependencies isolated, you can use a virtual environment.

### Using venv
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
pip install -r requirements.txt





