from settings import *
import pygame, sys
from sound.sound_manager import SoundManager
from entities.background import Background
from entities.player import Player
from entities.bead import Bead
from ui.buttons import *

class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.running = True
        self.state = "start"
        self.score = 0

        self.sounds = SoundManager()
        self.bg = Background(background_img)
        self.player = Player(player_img)
        self.bead = Bead(bead_up_img, bead_down_img)


    def draw_intro(self):
        # Загрузка и масштабирование фонового изображения
        background_image = pygame.image.load(intro_img).convert()
        scaled_background = pygame.transform.scale(background_image, (WIDTH, HEIGHT))

        # Отображение фона и текста
        self.screen.blit(scaled_background, (0, 0))

        pygame.display.flip()

        # Ожидание нажатия клавиши
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    self.state = "playing"

                    waiting = False

    def draw_menu(self):
        self.screen.fill((0, 20, 60))  # фон

        # Загрузка и масштабирование фонового изображения
        background_image = pygame.image.load(intro_img).convert()
        scaled_background = pygame.transform.scale(background_image, (WIDTH, HEIGHT))

        # Отображение фона и текста
        self.screen.blit(scaled_background, (0, 0))

        pygame.display.flip()

        self.draw_text("Выбери режим игры:", HEIGHT // 2 - 100)
        self.draw_text("1 - Обычный режим", HEIGHT // 2 - 40)
        self.draw_text("2 - Тайм-режим", HEIGHT // 2)
        self.draw_text("3 - Испытания", HEIGHT // 2 + 40)
        self.draw_text("4 - Настройки", HEIGHT // 2 + 80)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        self.game_mode = "classic"
                        waiting = False
                    elif event.key == pygame.K_2:
                        self.game_mode = "timed"
                        waiting = False
                    elif event.key == pygame.K_3:
                        self.game_mode = "challenge"
                        waiting = False
                    elif event.key == pygame.K_4:
                        self.state = "settings"
                        waiting = False

        self.state = "playing"
        self.sounds.start.play()
        self.sounds.bg.play(-1)
        self.sounds.bg_music.play(-2)

    def draw_text(self, text, y, color=(255, 255, 255)):
        rendered = self.font.render(text, True, color)
        rect = rendered.get_rect(center=(WIDTH // 2, y))
        self.screen.blit(rendered, rect)

    def reset(self):
        self.player = Player(player_img)
        self.bead = Bead(bead_up_img, bead_down_img)
        self.bg.scroll_x = 0
        self.score = 0

    def run(self):

        if self.state == "start":
            self.draw_intro()
            self.state = "menu"

        if self.state == "menu":
            self.draw_menu()

        while self.running:
            self.screen.fill((0, 0, 0))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.sounds.flap.play()

                    if self.state == "start":
                        self.state = "playing"
                        #add mode
                        if self.game_mode == "timed":
                            #таймер, ограничение по времени
                            self.draw_text("MODE timed", HEIGHT // 2 + 40)
                        #elif self.game_mode == "challenge":
                            self.draw_text("MODE challenge", HEIGHT // 2 + 40)
                    elif self.state == "game_over":
                        self.reset()
                        self.state = "playing"
                    elif self.state == "playing":
                        self.player.flap()


            if self.state == "playing":
                self.bg.update()
                self.bg.draw(self.screen)

                self.player.update()
                self.player.draw(self.screen)

                self.bead.update()
                self.bead.draw(self.screen)

                for bead in self.bead.items[:]:
                    if self.player.rect.colliderect(bead["rect"]):
                        if bead["kind"] == "up":
                            self.player.velocity = self.player.flap_strength * 1.5
                        else:
                            self.player.velocity += 5
                        self.bead.items.remove(bead)
                        self.score += 1
                        self.sounds.eat.play()

                score_text = self.font.render(f"Score: {self.score}", True, (0, 0, 0))
                self.screen.blit(score_text, (10, 10))

                if self.player.rect.top < 0 or self.player.rect.bottom > HEIGHT:
                    self.state = "game_over"
                    self.sounds.gameover.play()

            elif self.state == "game_over":
                self.bg.draw(self.screen)
                self.draw_text("Gameover", HEIGHT // 2 - 40)
                self.draw_text(f"Score: {self.score}", HEIGHT // 2)
                self.draw_text("Press SPACE to play again", HEIGHT // 2 + 40)

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()