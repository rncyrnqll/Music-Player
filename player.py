from tkinter import *
import pygame
from tkinter import filedialog
import time
from mutagen.mp3 import MP3
import tkinter.ttk as ttk

root = Tk()
root.title('Sounds')
root.iconbitmap('')
root.geometry("500x400")

# Initialize Pygame Mixer
pygame.mixer.init()

# Grab Song Length Time Info
def play_time():
    # check for double time
    if stopped:
        return
    # Grab Current Song Elapsed Time
    current_time = pygame.mixer.music.get_pos() / 1000

    # throw up temp label to get data
    #lider_label.config(text=f'Slider: {int(my_slider.get())} and Song Pos: {int(current_time)}')
    # convert time format
    converted_current_time = time.strftime('%M:%S', time.gmtime(current_time))

    # Get Currently Playing Song
    #current_song = song_box.curselection()
    # Grab song title from playlist
    song = song_box.get(ACTIVE)
    # add directory structure and mp3 to song title
    song = f'D:/VS Projects/MP3 Player/audio/{song}.mp3'
    # Load song with Mutagen
    song_mut = MP3(song)
    # Get Song Length
    global song_length
    song_length = song_mut.info.length
    # Concert to Time Format
    converted_song_length = time.strftime('%M:%S', time.gmtime(song_length))

    # Increase current time by 1 sec
    current_time +=1

    if int(my_slider.get()) == int(song_length):
        status_bar.config(text=f'Time Elapsed: {converted_song_length} of  {converted_song_length}  ')
    elif paused:
        pass
    elif int(my_slider.get()) == int(current_time):
        # Update Slider To Position
        slider_position = int(song_length)
        my_slider.config(to=slider_position, value=int(current_time))
    else:
        # Update Slider To Position
        slider_position = int(song_length)
        my_slider.config(to=slider_position, value=int(my_slider.get()))
        
        # convert time format
        converted_current_time = time.strftime('%M:%S', time.gmtime(int(my_slider.get())))
        
        # Output time to status bar
        status_bar.config(text=f'Time Elapsed: {converted_current_time} of  {converted_song_length}  ')

        # move this thing along by one sec
        next_time = int(my_slider.get()) + 1
        my_slider.config(value=next_time)


    # Output time to status bar
    #status_bar.config(text=f'Time Elapsed: {converted_current_time} of  {converted_song_length}  ')
    # update slider position value to current song position
    #my_slider.config(value=int(current_time))
    

    # update time
    status_bar.after(1000, play_time)

# Add Song Function
def add_song():
    song = filedialog.askopenfilename(initialdir='audio/', title="Choose A Song", filetypes=(("mp3 files", "*mp3"), ))
    
    #strip out the directory info and .mp3 extn from the song name
    song = song.replace("D:/VS Projects/MP3 Player/audio/", "")
    song = song.replace(".mp3", "")

    # Add song to list box
    song_box.insert(END, song)

# Add many songs to playlist
def add_many_songs():
    songs = filedialog.askopenfilenames(initialdir='audio/', title="Choose A Song", filetypes=(("mp3 files", "*mp3"), ))

    # Loop thru song list and replace directory info and mp3
    for song in songs:
        song = song.replace("D:/VS Projects/MP3 Player/audio/", "")
        song = song.replace(".mp3", "")
        # Insert into playlist
        song_box.insert(END, song)

# Play selected song
def play():
    # set stopped var to false so song can play
    global stopped
    stopped = False
    song = song_box.get(ACTIVE)
    song = f'D:/VS Projects/MP3 Player/audio/{song}.mp3'

    pygame.mixer.music.load(song)
    pygame.mixer.music.play(loops=0)

    # Call the play_time function to get song length
    play_time()

    
    # update slider to position
    #slider_position = int(song_length)
    #my_slider.config(to=slider_position, value=0)
    current_volume = pygame.mixer.music.get_volume()
    #slider_label.config(text=current_volume * 100)

    # get current volume
    current_volume = pygame.mixer.music.get_volume()
    # time by 100 to make it easier to work with
    current_volume = current_volume * 100
    #slider_label.config(text=current_volume * 100)

    # change vol meter pic
    if int(current_volume) == 0:
        volume_meter.config(image=vol0)
    elif int(current_volume) >= 1 and float(current_volume) <= 12.5:
        volume_meter.config(image=vol1)
    elif float(current_volume) >= 12.5 and int(current_volume) <= 25:
        volume_meter.config(image=vol2)
    elif int(current_volume) >= 25 and int(current_volume) <= 50:
        volume_meter.config(image=vol3)
    elif int(current_volume) >= 50 and int(current_volume) <= 75:
        volume_meter.config(image=vol4)
    elif int(current_volume) >= 75 and int(current_volume) <= 100:
        volume_meter.config(image=vol5)
        
# Stop playing current song
global stopped
stopped = False
def stop():
    # reset slider and status bar
    status_bar.config(text='')
    my_slider.config(value=0)
    # stop song from playing
    pygame.mixer.music.stop()
    song_box.selection_clear(ACTIVE)

    # Clear the status bar
    status_bar.config(text='')

    # set stop var to true
    global stopped
    stopped = True

# Play The Next Song in the playlist
def next_song():
    # reset slider and status bar
    status_bar.config(text='')
    my_slider.config(value=0)

    # Get the current song tuply number
    next_one = song_box.curselection()
    # Add one to the current song number
    next_one = next_one[0]+1
    # Grab song title from playlist
    song = song_box.get(next_one)
    # add directory structure and mp3 to song title
    song = f'D:/VS Projects/MP3 Player/audio/{song}.mp3'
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
    # reset slider and status bar
    status_bar.config(text='')
    my_slider.config(value=0)

    # Get the current song tuply number
    back_one = song_box.curselection()
    # Add one to the current song number
    back_one = back_one[0]-1
    # Gtab song title from playlist
    song = song_box.get(back_one)
    # add directory structure and mp3 to song title
    song = f'D:/VS Projects/MP3 Player/audio/{song}.mp3'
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
    stop()
    # Delete Currently Selected Song
    song_box.delete(ANCHOR)
    # Stop Music if it's playing
    pygame.mixer.music.stop()

# Delete All songs
def delete_all_songs():
    stop()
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

#Create slider function
def slide(x):
    #slider_label.config(text=f'{int(my_slider.get())} of {int(song_length)}')
    song = song_box.get(ACTIVE)
    song = f'D:/VS Projects/MP3 Player/audio/{song}.mp3'

    pygame.mixer.music.load(song)
    pygame.mixer.music.play(loops=0, start=int(my_slider.get()))

# create volume function
def volume(x):
    pygame.mixer.music.set_volume(volume_slider.get())

    # get current volume
    current_volume = pygame.mixer.music.get_volume()
    # time by 100 to make it easier to work with
    current_volume = current_volume * 100
    #slider_label.config(text=current_volume * 100)

    # change vol meter pic
    if int(current_volume) == 0:
        volume_meter.config(image=vol0)
    elif int(current_volume) >= 1 and float(current_volume) <= 12.5:
        volume_meter.config(image=vol1)
    elif float(current_volume) >= 12.5 and int(current_volume) <= 25:
        volume_meter.config(image=vol2)
    elif int(current_volume) >= 25 and int(current_volume) <= 50:
        volume_meter.config(image=vol3)
    elif int(current_volume) >= 50 and int(current_volume) <= 75:
        volume_meter.config(image=vol4)
    elif int(current_volume) >= 75 and int(current_volume) <= 100:
        volume_meter.config(image=vol5)

# create master frame
master_frame = Frame(root)
master_frame.pack(pady=20)

# Create Playlist Box
song_box = Listbox(master_frame, bg="black", fg="green", width=60, selectbackground="gray", selectforeground="black")
song_box.grid(row=0, column=0)

# Define Player Control Buttons Images
back_btn_img = PhotoImage(file='icons/back.png')
forward_btn_img = PhotoImage(file='icons/next.png')
play_btn_img = PhotoImage(file='icons/play.png')
pause_btn_img = PhotoImage(file='icons/pause.png')
stop_btn_img = PhotoImage(file='icons/stop.png')

# define volume control images
global vol0
global vol1
global vol2
global vol3
global vol4
global vol5
vol0 = PhotoImage(file='icons/vol0.png')
vol1 = PhotoImage(file='icons/vol1.png')
vol2 = PhotoImage(file='icons/vol2.png')
vol3 = PhotoImage(file='icons/vol3.png')
vol4 = PhotoImage(file='icons/vol4.png')
vol5 = PhotoImage(file='icons/vol5.png')

# Create Player Control Frame
controls_frame = Frame(master_frame)
controls_frame.grid(row=1, column=0, pady=20)

# create volume meter
volume_meter = Label(master_frame, image=vol0)
volume_meter.grid(row=1, column=1, padx=10)

# create volume label frame
volume_frame = LabelFrame(master_frame, text="Volume")
volume_frame.grid(row=0, column=1, padx=30)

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

# Create music position slider
my_slider = ttk.Scale(master_frame, from_=0, to=100, orient=HORIZONTAL, value=0, command=slide, length=360)
my_slider.grid(row=2, column=0, pady=10)

# create volume slider
volume_slider = ttk.Scale(volume_frame, from_=0, to=1, orient=VERTICAL, value=1, command=volume, length=125)
volume_slider.pack(pady=10)


# Create Temporary Slider Label
#slider_label = Label(root, text="0")
#slider_label.pack(pady=10)

root.mainloop()
