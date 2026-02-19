import pygame

class Pipe(pygame.Rect):
    def __init__(self, image, x, y, width, height):
        super().__init__(x, y, width, height)
        self.image = image
        self.passed = False


class Bird(pygame.Rect):
    def __init__(self, image, x, y, width, height):
        super().__init__(x, y, width, height)
        self.image = image
