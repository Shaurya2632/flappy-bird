import pygame
from src.settings import *
from src.utils import load_image

def load_assets():
    background = load_image(BACKGROUND_IMAGE, WIDTH, HEIGHT)
    base = load_image(BASE_IMAGE, WIDTH, HEIGHT - int(GROUND_Y))
    bird_img = load_image(BIRD_IMAGE, 60, 60)
    pipe_img = load_image(PIPE_IMAGE, PIPE_WIDTH, PIPE_HEIGHT)

    bird_mask = pygame.mask.from_surface(bird_img)
    pipe_mask = pygame.mask.from_surface(pipe_img)

    return background, base, bird_img, pipe_img, bird_mask, pipe_mask
