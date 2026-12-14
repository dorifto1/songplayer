import os
import pygame
from PIL import Image, ImageTk
import tkinter as tk

# The folder this file is in, so the songs and pictures are found
# even if you run the program from a different folder
folder = os.path.dirname(os.path.abspath(__file__))

# Playlist: each song has its file, its info and its album art
playlist = [
    {"title": "Die For You", "artist": "The Weeknd", "file": "Die For You.mp3", "art": "WeekndAlbum.jpg"},
    {"title": "Starboy", "artist": "The Weeknd", "file": "Starboy.mp3", "art": "WeekndAlbum.jpg"},
    {"title": "Save Your Tears", "artist": "The Weeknd", "file": "Save Your Tears.mp3", "art": "The_Weeknd_cover.png"},
]
current = 0  # which song in the playlist is playing

window = tk.Tk()
window.geometry("600x600")
window.title("Song player")

pygame.mixer.init()
img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)
song_name = tk.Label(window, text="Pick a song", font=("Arial", 14, "bold"))
song_name.pack()


def play(number):
    global current
    current = number % len(playlist)  # % wraps back to the first song after the last one
    song = playlist[current]

    pygame.mixer.music.load(os.path.join(folder, song["file"]))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)  # volume goes from 0.0 to 1.0

    pic = Image.open(os.path.join(folder, song["art"]))
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img

    song_name.config(text=song["title"] + " - " + song["artist"])


def next_song():
    play(current + 1)
def back_song():
    play(current - 1)
def pause_song():
    pygame.mixer.music.pause()
def play_song():
    pygame.mixer.music.unpause()


bu_row = tk.Frame(window)
bu_row.pack(pady=10)
tk.Button(bu_row, text="Continue", command=play_song).pack(side="bottom", padx=5)
tk.Button(bu_row, text="Pause", command=pause_song).pack(side="bottom", padx=5)
tk.Button(bu_row, text="Next", command=next_song).pack(side="bottom", padx=5)
tk.Button(bu_row, text="Back", command=back_song).pack(side="bottom", padx=5)

# One button for each song in the playlist
for number, song in enumerate(playlist):
    tk.Button(bu_row, text=song["title"] + " - " + song["artist"],
              command=lambda n=number: play(n)).pack(side="top", padx=5)

tk.Label(window, bg="white").pack(fill="both")

window.mainloop()
