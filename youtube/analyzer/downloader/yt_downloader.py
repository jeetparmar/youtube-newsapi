import yt_dlp
import os

def download_audio(youtube_url, output_path="output"):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_path,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': False,  # enable logs
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])
    final_path = f"{output_path}.mp3"
    if not os.path.exists(final_path):
        raise FileNotFoundError(f"FFmpeg failed. Expected file: {final_path}")
    
    return final_path
