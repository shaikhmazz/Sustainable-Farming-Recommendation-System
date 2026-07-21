from pytube import Playlist, YouTube
import os
import re

url = "https://www.youtube.com/watch?v=XO8wew38VM8&list=PL9bw4S5ePsEG_nRuruWzLzfXeqNIWOtHe"
p = Playlist(url)

# Clean title for Windows folder
folder = re.sub(r'[\\/*?:"<>|]', "", p.title) or "YouTube_Playlist"
os.makedirs(folder, exist_ok=True)

print(f"Downloading playlist: {p.title} with {len(p.video_urls)} videos")

for link in p.video_urls:
    try:
        yt = YouTube(link)
        print(f"Downloading {yt.title}...")
        yt.streams.get_highest_resolution().download(output_path=folder)
    except Exception as e:
        print(f"❌ Skipped {link} → {e}")

