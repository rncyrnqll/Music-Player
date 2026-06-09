from tkinter import *
import pygame
from tkinter import filedialog
import time
from mutagen.mp3 import MP3

root = Tk()
root.title('Sounds')
root.iconbitmap('')
root.geometry("500x350")

# Initialize Pygame Mixer
pygame.mixer.init()

# Grab Song Length Time Info
def play_time():
    # Grab Current Song Elapsed Time
    current_time = pygame.mixer.music.get_pos() / 1000

    # convert time format
    converted_current_time = time.strftime('%M:%S', time.gmtime(current_time))

    # Get Currently Playing Song
    #current_song = song_box.curselection()
    # Grab song title from playlist
    song = song_box.get(ACTIVE)
    # add directory structure and mp3 to song title
    song = f'C:/Users/Rency/Desktop/Sounds/audio/{song}.mp3'
    # Load song with Mutagen
    song_mut = MP3(song)
    # Get Song Length
    song_length = song_mut.info.length
    # Concert to Time Format
    converted_song_length = time.strftime('%M:%S', time.gmtime(song_length))

    # Output time to status bar
    status_bar.config(text=f'Time Elapsed: {converted_current_time} of  {converted_song_length}  ')

    # update time
    status_bar.after(1000, play_time)

# Add Song Function
def add_song():
    song = filedialog.askopenfilename(initialdir='audio/', title="Choose A Song", filetypes=(("mp3 files", "*mp3"), ))
    
    #strip out the directory info and .mp3 extn from the song name
    song = song.replace("C:/Users/Rency/Desktop/Sounds/audio/", "")
    song = song.replace(".mp3", "")

    # Add song to list box
    song_box.insert(END, song)

# Add many songs to playlist
def add_many_songs():
    songs = filedialog.askopenfilenames(initialdir='audio/', title="Choose A Song", filetypes=(("mp3 files", "*mp3"), ))

    # Loop thru song list and replace directory info and mp3
    for song in songs:
        song = song.replace("C:/Users/Rency/Desktop/Sounds/audio/", "")
        song = song.replace(".mp3", "")
        # Insert into playlist
        song_box.insert(END, song)

# Play selected song
def play():
    song = song_box.get(ACTIVE)
    song = f'C:/Users/Rency/Desktop/Sounds/audio/{song}.mp3'

    pygame.mixer.music.load(song)
    pygame.mixer.music.play(loops=0)

    # Call the play_time function to get song length
    play_time()

# Stop playing current song
def stop():
    pygame.mixer.music.stop()
    song_box.selection_clear(ACTIVE)

    # Clear the status bar
    status_bar.config(text='')

# Play The Next Song in the playlist
def next_song():
    # Get the current song tuply number
    next_one = song_box.curselection()
    # Add one to the current song number
    next_one = next_one[0]+1
    # Grab song title from playlist
    song = song_box.get(next_one)
    # add directory structure and mp3 to song title
    song = f'C:/Users/Rency/Desktop/Sounds/audio/{song}.mp3'
    # Load and play song
    pygame.mixer.music.load(song)
    pygame.mixer.music.play(loops=0)

    # Clear active bar in playlist listbox
    song_box.selection_clear(0, END)

    # Activate new song bar
    song_box.activate(next_one)

    # Set Activate Bar to Next Song
    song_box.selection_set(next_one, last=None)

# Play Previous Song in the playlist
def previous_song():
    # Get the current song tuply number
    back_one = song_box.curselection()
    # Add one to the current song number
    back_one = back_one[0]-1
    # Gtab song title from playlist
    song = song_box.get(back_one)
    # add directory structure and mp3 to song title
    song = f'C:/Users/Rency/Desktop/Sounds/audio/{song}.mp3'
    # Load and play song
    pygame.mixer.music.load(song)
    pygame.mixer.music.play(loops=0)

    # Clear active bar in playlist listbox
    song_box.selection_clear(0, END)

    # Activate new song bar
    song_box.activate(back_one)

    # Set Activate Bar to Next Song
    song_box.selection_set(back_one, last=None)

# Delete A Song
def delete_song():
    # Delete Currently Selected Song
    song_box.delete(ANCHOR)
    # Stop Music if it's playing
    pygame.mixer.music.stop()

# Delete All songs
def delete_all_songs():
    # Delete All Songs
    song_box.delete(0, END)
    # Stop Music if it's playing
    pygame.mixer.music.stop()

# Create Global Pause Variable
global paused
paused = False

# Pause and Unpause The Current Song
def pause(is_paused):
    global paused
    paused = is_paused

    if paused:
        # Unpause
        pygame.mixer_music.unpause()
        paused = False
    else:
        # Pause
        pygame.mixer_music.pause()
        paused = True

# Create Playlist Box
song_box = Listbox(root, bg="black", fg="green", width=60, selectbackground="gray", selectforeground="black")
song_box.pack(pady=20)

# Define Player Control Buttons Images
back_btn_img = PhotoImage(file='icons/back.png')
forward_btn_img = PhotoImage(file='icons/next.png')
play_btn_img = PhotoImage(file='icons/play.png')
pause_btn_img = PhotoImage(file='icons/pause.png')
stop_btn_img = PhotoImage(file='icons/stop.png')

# Create Player Control Frame
controls_frame = Frame(root)
controls_frame.pack()

# Create Player Control Buttons
back_button = Button(controls_frame, image=back_btn_img, borderwidth=1, command=previous_song)
forward_button = Button(controls_frame, image=forward_btn_img, borderwidth=1, command=next_song)
play_button = Button(controls_frame, image=play_btn_img, borderwidth=1, command=play)
pause_button = Button(controls_frame, image=pause_btn_img, borderwidth=1, command=lambda: pause(paused))
stop_button = Button(controls_frame, image=stop_btn_img, borderwidth=1, command=stop)

back_button.grid(row=0, column=0, padx=10)
forward_button.grid(row=0, column=1, padx=10) 
play_button.grid(row=0, column=2, padx=10)
pause_button.grid(row=0, column=3, padx=10)
stop_button.grid(row=0, column=4, padx=10)

# Create Menu
my_menu = Menu(root)
root.config(menu=my_menu)

# Add Add Song Menu
add_song_menu = Menu(my_menu)
my_menu.add_cascade(label="Add songs", menu=add_song_menu)
add_song_menu.add_command(label="Add One Song to Playlist", command=add_song)
# Add Many Songs to Playlist
add_song_menu.add_command(label="Add Many Songs to Playlist", command=add_many_songs)

# Create Delete Song Menu
remove_song_menu = Menu(my_menu)
my_menu.add_cascade(label="Remove Songs", menu=remove_song_menu)
remove_song_menu.add_command(label="Delete A Song From Playlist", command=delete_song)
remove_song_menu.add_command(label="Delete All Songs From Playlist", command=delete_all_songs)

# Create Status Bar
status_bar = Label(root, text='', bd=1, relief=GROOVE, anchor=E)
status_bar.pack(fill=X, side=BOTTOM, ipady=2)



root.mainloop()
