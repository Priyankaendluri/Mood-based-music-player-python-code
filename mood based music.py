import pygame
import os
import random
import time

# Initialize pygame mixer
pygame.mixer.init()

# Define moods and corresponding music folder paths
mood_folders = {
    "happy": "music/happy",
    "sad": "music/sad",
    "relax": "music/relax",
    "energetic": "music/energetic"
}

def get_music_files(folder):
    # Return list of mp3 or wav files in folder
    files = []
    for file in os.listdir(folder):
        if file.endswith(".mp3") or file.endswith(".wav"):
            files.append(os.path.join(folder, file))
    return files

def play_music(file):
    pygame.mixer.music.load(file)
    pygame.mixer.music.play()
    print(f"Now playing: {os.path.basename(file)}")

def stop_music():
    pygame.mixer.music.stop()

def mood_music_player():
    print("Welcome to the Mood-Based Music Player!")
    print("Available moods: happy, sad, relax, energetic")
    mood = input("Enter your mood: ").lower()

    if mood not in mood_folders:
        print("Sorry, mood not recognized. Try again.")
        return

    music_files = get_music_files(mood_folders[mood])
    if not music_files:
        print(f"No music files found for mood '{mood}'.")
        return

    print(f"Playing {mood} music... Press Ctrl+C to stop.")

    try:
        while True:
            song = random.choice(music_files)
            play_music(song)

            # Wait until song finishes before playing next
            while pygame.mixer.music.get_busy():
                time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopping music. Goodbye!")
        stop_music()

if __name__ == "__main__":
    mood_music_player()

