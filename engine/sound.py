import pygame

def init_mixer():
    pygame.mixer.init()

def load_music(path):
    try:
        pygame.mixer.music.load(path)
    except pygame.error as e:
        print(f"Error loading music {path}: {e}")

def play_music(loops=-1):
    pygame.mixer.music.play(loops)

def stop_music():
    pygame.mixer.music.stop()

def fadeout_music(time):
    pygame.mixer.music.fadeout(time)
