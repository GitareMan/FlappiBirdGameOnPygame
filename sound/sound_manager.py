from settings import *
import pygame


class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.flap = pygame.mixer.Sound(flap_sound)
        self.bg = pygame.mixer.Sound(bg_sound)
        self.bg.set_volume(0.5)
        self.bg_music = pygame.mixer.Sound(background_music)
        self.bg_music.set_volume(0.5)
        self.eat = pygame.mixer.Sound(eat_sound)
        self.start = pygame.mixer.Sound(start_sound)
        self.start.set_volume(0.5)
        self.gameover = pygame.mixer.Sound(gameover_sound)