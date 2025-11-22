from settings import *
import pygame,random


class Bead:
    def __init__(self, apple_img, tomato_img):
        self.apple = pygame.image.load(apple_img).convert_alpha()
        self.tomato = pygame.image.load(tomato_img).convert_alpha()
        self.items = []
        self.timer = 0

    def spawn(self):
        y = random.randint(50, HEIGHT - 50)
        kind = random.choice(["up", "down"])
        img = self.apple if kind == "up" else self.tomato
        rect = img.get_rect(midleft=(WIDTH, y))
        self.items.append({"rect": rect, "kind": kind, "img": img})

    def update(self):
        self.timer += 1
        if self.timer > 60:
            self.spawn()
            self.timer = 0
        for bead in self.items:
            bead["rect"].x -= 4

    def draw(self, screen):
        for bead in self.items:
            screen.blit(bead["img"], bead["rect"])
