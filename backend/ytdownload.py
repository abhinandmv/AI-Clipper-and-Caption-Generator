from pytubefix import YouTube
from pytubefix.cli import on_progress


url1 = "https://youtu.be/SOG0GmKts_I?si=-9MJfSGtbV_BNeId"
url2 = "https://youtu.be/MStGGQxJuoA?si=ZAZ5322_PCL5QPKC"


yt = YouTube(url2 , on_progress_callback=on_progress)


print(yt.title)

yt.streams.get_highest_resolution().download()
