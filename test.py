from settings import *
import pygame,sys
from ui.buttons import *

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Button test")


def start_game():
    print("start")

def exit_game():
    print("exit")


def drow_menu():
    font = pygame.font.SysFont("Arial", 32)
    colors = {
        'normal': (50, 50, 200),
        'hover': (80, 80, 255),
        'text': (255, 255, 255)
    }


    running = True
    while running:
        screen.fill((0,0,0))

        start_button = UIButton((WIDTH / 2 - (200 / 2), 200, 200, 60), "Start", font, colors, callback=start_game)
        exit_button = UIButton((WIDTH / 2 - (200 / 2), 300, 200, 60), "Exit", font, colors, callback=exit_game)
        ui = UIManager()
        ui.add(start_button)
        ui.add(exit_button)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            ui.handle_event(event)

        mouse_pos = pygame.mouse.get_pos()
        ui.update(mouse_pos)


        ui.draw(screen)
        pygame.display.flip()




drow_menu()