import os
import pygame
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk

# The folder this file is in, so the songs and pictures are found
# even if you run the program from a different folder
folder = os.path.dirname(os.path.abspath(__file__))

# Playlist: each song has its file, its info and its album art
playlist = [
    {"title": "MASHA FUNK", "artist": "MASHA", "album": "MASHABOMBASTICPHONKCOLLETION", "file": "songs/song1.mp3", "art": "art/song1.jpg"},
    {"title": "OLD TOWN ROAD", "artist": "LIL NAS X", "album": "7", "file": "songs/song2.mp3", "art": "art/song2.jpg"},
    {"title": "JENSEN HUANG PHONK", "artist": "MRLEATHERJACKET^3", "album": "CHINESESPY", "file": "songs/song3.mp3", "art": "art/song3.png"},
]

# Colors
BG = "white"
TEXT = "#222222"
GRAY = "#999999"
LIGHT = "#f2f2f2"

window = tk.Tk()
window.geometry("400x620")
window.title("Song player")
window.configure(bg=BG)
window.resizable(False, False)

# "clam" is drawn by tkinter itself, so the buttons look the same on Mac and Windows
style = ttk.Style()
style.theme_use("clam")
# Song rows: flat text, light gray when the mouse is over them
style.configure("Song.TButton", background=BG, foreground=TEXT, borderwidth=0,
                focusthickness=0, font=("Helvetica", 13), padding=(10, 8), anchor="w")
style.map("Song.TButton", background=[("active", LIGHT)])
# The song that is playing gets bold text
style.configure("Playing.TButton", background=BG, foreground=TEXT, borderwidth=0,
                focusthickness=0, font=("Helvetica", 13, "bold"), padding=(10, 8), anchor="w")
style.map("Playing.TButton", background=[("active", LIGHT)])
# Pause / Continue: small gray boxes
style.configure("Control.TButton", background=LIGHT, foreground=TEXT, borderwidth=0,
                focusthickness=0, font=("Helvetica", 12), padding=(16, 6))
style.map("Control.TButton", background=[("active", "#e4e4e4")])

pygame.mixer.init()

# --- Album art (a light gray square until a song is picked) ---
blank = tk.PhotoImage(width=250, height=250)
blank.put(LIGHT, to=(0, 0, 250, 250))
img_store = tk.Label(window, image=blank, bg=BG)
img_store.pack(pady=(30, 15))

# --- Song name and artist ---
title_label = tk.Label(window, text="Pick a song", font=("Helvetica", 16, "bold"), fg=TEXT, bg=BG)
title_label.pack()
artist_label = tk.Label(window, text=" ", font=("Helvetica", 12), fg=GRAY, bg=BG)
artist_label.pack(pady=(2, 20))

song_buttons = []


def play(number):
    song = playlist[number]

    pygame.mixer.music.load(os.path.join(folder, song["file"]))
    pygame.mixer.music.play(loops=0, start=0.0, fade_ms=0)
    pygame.mixer.music.set_volume(1.0)  # volume goes from 0.0 to 1.0

    pic = Image.open(os.path.join(folder, song["art"]))
    pic = pic.resize((250, 250))
    img = ImageTk.PhotoImage(pic)
    img_store.config(image=img)
    img_store.image = img

    title_label.config(text=song["title"])
    artist_label.config(text=song["artist"])

    # Make the playing song bold and the others normal
    for i, button in enumerate(song_buttons):
        button.config(style="Playing.TButton" if i == number else "Song.TButton")


def pause_song():
    pygame.mixer.music.pause()
def play_song():
    pygame.mixer.music.unpause()


# --- Playlist: one flat row for each song ---
list_box = tk.Frame(window, bg=BG)
list_box.pack(fill="x", padx=40)
for number, song in enumerate(playlist):
    button = ttk.Button(list_box, text=song["title"],
                        style="Song.TButton", command=lambda n=number: play(n))
    button.pack(fill="x")
    song_buttons.append(button)

# --- Pause / Continue side by side ---
bu_row = tk.Frame(window, bg=BG)
bu_row.pack(pady=20)
ttk.Button(bu_row, text="Pause", style="Control.TButton", command=pause_song).pack(side="left", padx=5)
ttk.Button(bu_row, text="Continue", style="Control.TButton", command=play_song).pack(side="left", padx=5)

window.mainloop()
