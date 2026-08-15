import pygame
from pygame import mixer
mixer.init()
def load_sounds():
    sounds = {}
    for key, filename in keys.items():
        sounds[key] = mixer.Sound(f'assets\sounds\{filename}')
    return sounds