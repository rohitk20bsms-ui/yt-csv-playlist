from pytube import YouTube

def fetch_metadata(youtube_url):
    """
    Pull basic metadata from a YouTube link.
    Best-effort only.
    """

    yt = YouTube(youtube_url)

    title = yt.title
    artist = yt.author  # uploader / channel name
    year = yt.publish_date.year if yt.publish_date else ""

    return {
        "Song Name": title,
        "Artist": artist,
        "Link-YT": youtube_url,
        "Release year": year
    }
