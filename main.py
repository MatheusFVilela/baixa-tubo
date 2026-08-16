from pytubefix import YouTube
from pytubefix.cli import on_progress

url = input("digite a URL do YouTube:")

yt = YouTube(url, on_progress_callback=on_progress)
ys = yt.streams.get_highest_resolution()
print(yt.title)
ys.download(output_path="C:\\Users\\pante\\Documents\\baixa-tubo")
