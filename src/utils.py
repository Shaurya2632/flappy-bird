import pygame

def load_image(path, width, height, rotate=False):
    image = pygame.image.load(path)
    if rotate:
        image = pygame.transform.rotate(image, 180)
    return pygame.transform.scale(image, (width, height))
