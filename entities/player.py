from settings import *
import pygame

class Player:
    def __init__(self, image):
        self.image = pygame.image.load(image).convert_alpha()
        self.rect = self.image.get_rect(center=(50, HEIGHT // 2))
        self.velocity = 0
        self.gravity = 0.5
        self.flap_strength = -8

    def flap(self):
        self.velocity = self.flap_strength

    def update(self):
        self.velocity += self.gravity
        self.rect.y += int(self.velocity)

    def draw(self, screen):
        screen.blit(self.image, self.rect)
