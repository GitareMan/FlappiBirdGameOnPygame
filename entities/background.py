
import pygame


class Background:
    def __init__(self, image):
        self.image = pygame.image.load(image).convert()
        self.width = self.image.get_width()
        self.scroll_x = 0
        self.speed = 1

    def update(self):
        self.scroll_x -= self.speed
        if self.scroll_x <= -self.width:
            self.scroll_x = 0

    def draw(self, screen):
        screen.blit(self.image, (self.scroll_x, 0))
        screen.blit(self.image, (self.scroll_x + self.width, 0))
