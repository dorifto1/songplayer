import os
import pygame
from PIL import Image, ImageTk
import tkinter as tk

# The folder this file is in, so the songs and pictures are found
# even if you run the program from a different folder
folder = os.path.dirname(os.path.abspath(__file__))

window = tk.Tk()
window.geometry("400x620")
window.title("Song player")

pygame.mixer.init()

# Album art shows here once a song is picked
img_store = tk.Label(window, bg="white")
img_store.pack(fill="both", expand=True)


def song1():
    pygame.mixer.music.load(os.path.join(folder, "songs/song1.mp3"))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)  # volume goes from 0.0 to 1.0

    pic = Image.open(os.path.join(folder, "art/song1.jpg"))
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img


def song2():
    pygame.mixer.music.load(os.path.join(folder, "songs/song2.mp3"))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)

    pic = Image.open(os.path.join(folder, "art/song2.jpg"))
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img


def song3():
    pygame.mixer.music.load(os.path.join(folder, "songs/song3.mp3"))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)

    pic = Image.open(os.path.join(folder, "art/song3.png"))
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img


def pause_song():
    pygame.mixer.music.pause()
def play_song():
    pygame.mixer.music.unpause()


bu_row = tk.Frame(window)
bu_row.pack(pady=10)

tk.Button(bu_row, text="MASHA FUNK - MASHA", command=song1).pack(side="top", padx=5)
tk.Button(bu_row, text="OLD TOWN ROAD - LIL NAS X", command=song2).pack(side="top", padx=5)
tk.Button(bu_row, text="JENSEN HUANG PHONK - MRLEATHERJACKET^3", command=song3).pack(side="top", padx=5)
tk.Button(bu_row, text="Pause", command=pause_song).pack(side="top", padx=5)
tk.Button(bu_row, text="Continue", command=play_song).pack(side="top", padx=5)

window.mainloop()
