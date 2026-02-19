import pygame
import random
from src.settings import *
from src.entities import Pipe, Bird
from src.utils import load_image

class FlappyBird:
    def __init__(self, window, assets):
        self.window = window
        (
            self.background,
            self.base,
            self.bird_img,
            self.pipe_img,
            self.bird_mask,
            self.pipe_mask,
        ) = assets

        self.font = pygame.font.SysFont("Calibri", 48, bold=True)

        self.bird = Bird(self.bird_img, WIDTH // 8, HEIGHT // 2, BIRD_WIDTH, BIRD_HEIGHT)
        self.velocity = 0
        self.pipes = []
        self.score = 0
        self.game_over = False
        self.pipe_spawn_time = INITIAL_PIPE_SPAWN

        self.pipe_event = pygame.USEREVENT + 1
        pygame.time.set_timer(self.pipe_event, self.pipe_spawn_time)

    def create_pipe(self):
        min_top_y = -150
        max_top_y = -40
        random_y = random.randint(min_top_y, max_top_y)
        opening = HEIGHT / 4.2

        top_pipe = Pipe(
            pygame.transform.rotate(self.pipe_img, 180),
            WIDTH,
            random_y,
            PIPE_WIDTH,
            PIPE_HEIGHT,
        )

        bottom_pipe = Pipe(
            self.pipe_img,
            WIDTH,
            random_y + PIPE_HEIGHT + opening,
            PIPE_WIDTH,
            PIPE_HEIGHT,
        )

        self.pipes.extend([top_pipe, bottom_pipe])

        self.pipe_spawn_time = max(self.pipe_spawn_time - PIPE_DELAY, 500)
        pygame.time.set_timer(self.pipe_event, self.pipe_spawn_time)

    def update(self):
        if self.game_over:
            return

        self.velocity += GRAVITY
        self.bird.y = min(max(self.bird.y + self.velocity, 0), HEIGHT)

        if self.bird.bottom >= HEIGHT:
            self.game_over = True
            return

        for pipe in self.pipes:
            pipe.x += PIPE_SPEED

            if not pipe.passed and pipe.top > 0 and self.bird.centerx > pipe.right:
                self.score += 1
                pipe.passed = True

            offset = (pipe.x - self.bird.x, pipe.y - self.bird.y)
            if self.bird_mask.overlap(self.pipe_mask, offset):
                self.game_over = True

        if self.pipes and self.pipes[0].right < -PIPE_WIDTH:
            self.pipes.pop(0)

    def draw(self):
        self.window.blit(self.background, (0, 0))
        self.window.blit(self.base, (0, int(GROUND_Y)))
        self.window.blit(self.bird.image, self.bird)

        for pipe in self.pipes:
            self.window.blit(pipe.image, pipe)

        label = f"{int(self.score)}"
        if self.game_over:
            label = f"Game Over: {int(self.score)}"

        text_surface = self.font.render(label, True, "white")
        self.window.blit(
            text_surface,
            text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 200)),
        )

        pygame.display.update()
