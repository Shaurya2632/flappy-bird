import pygame
from src.settings import *
from src.assets import load_assets
from src.game import FlappyBird

pygame.init()

window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

assets = load_assets()
game = FlappyBird(window, assets)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == game.pipe_event and not game.game_over:
            game.create_pipe()

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                game.velocity = -5

    game.update()
    game.draw()
    clock.tick(FPS)

pygame.quit()
