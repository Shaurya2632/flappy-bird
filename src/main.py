import pygame
import random


class Pipe(pygame.Rect):
    def __init__(self, image, x, y, width, height):
        super().__init__(x, y, width, height)
        self.image = image
        self.passed = False


class Bird(pygame.Rect):
    def __init__(self, image, x, y, width, height):
        super().__init__(x, y, width, height)
        self.image = image


def load_image(path, width, height, rotate=False):
    image = pygame.image.load(path)
    if rotate:
        image = pygame.transform.rotate(image, 180)
    return pygame.transform.scale(image, (width, height))


def create_pipe():
    global pipe_spawn_time

    min_top_y = -150
    max_top_y = -40
    random_y = random.randint(min_top_y, max_top_y)
    opening = HEIGHT / 4.2

    top_pipe = Pipe(
        load_image(PIPE_IMAGE, PIPE_WIDTH, PIPE_HEIGHT, True),
        WIDTH,
        random_y,
        PIPE_WIDTH,
        PIPE_HEIGHT,
    )

    bottom_pipe = Pipe(
        load_image(PIPE_IMAGE, PIPE_WIDTH, PIPE_HEIGHT),
        WIDTH,
        random_y + PIPE_HEIGHT + opening,
        PIPE_WIDTH,
        PIPE_HEIGHT,
    )

    pipes.extend([top_pipe, bottom_pipe])
    pipe_spawn_time = max(pipe_spawn_time - PIPE_DELAY, 500)
    pygame.time.set_timer(pipe_event, pipe_spawn_time)


def draw():
    window.blit(background_image, (0, 0))
    window.blit(base_image, (0, int(GROUND_Y)))
    window.blit(bird.image, bird)

    for pipe in pipes:
        window.blit(pipe.image, pipe)

    label = f"{int(score)}"
    if game_over:
        label = f"Game Over: {int(score)}"

    text_surface = font.render(label, True, "white")
    window.blit(text_surface, text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 200)))
    pygame.display.update()


def update_game():
    global velocity_bird, score, game_over

    velocity_bird += GRAVITY
    bird.y = min(max(bird.y + velocity_bird, 0), HEIGHT)

    if bird.bottom >= HEIGHT:
        game_over = True
        return

    for pipe in pipes:
        pipe.x += PIPE_SPEED

        if not pipe.passed and pipe.top > 0 and bird.centerx > pipe.right:
            score += 1
            pipe.passed = True

        offset = (pipe.x - bird.x, pipe.y - bird.y)
        if bird_mask.overlap(pipe_mask, offset):
            game_over = True

    if pipes and pipes[0].right < -PIPE_WIDTH:
        pipes.pop(0)


pygame.init()

WIDTH = 350
HEIGHT = 600
FPS = 60

GROUND_Y = HEIGHT * 0.8

BIRD_WIDTH = 34
BIRD_HEIGHT = 24

PIPE_WIDTH = 50
PIPE_HEIGHT = 300

PIPE_SPEED = -2
GRAVITY = 0.35
velocity_bird = 0

PIPE_DELAY = 20
pipe_spawn_time = 1500

BASE = r"E:\coding\Python\Game-Python\flappy_bird\src\assets\images"
BIRD_IMAGE = BASE + r"\bird.png"
PIPE_IMAGE = BASE + r"\pipe.png"
BACKGROUND_IMAGE = BASE + r"\background.png"
BASE_IMAGE = BASE + r"\ground.png"

window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

font = pygame.font.SysFont("Calibri", 48, bold=True)
clock = pygame.time.Clock()

background_image = load_image(BACKGROUND_IMAGE, WIDTH, HEIGHT)
base_image = load_image(BASE_IMAGE, WIDTH, HEIGHT - int(GROUND_Y))
bird_image = load_image(BIRD_IMAGE, 60, 60)

bird = Bird(bird_image, WIDTH // 8, HEIGHT // 2, BIRD_WIDTH, BIRD_HEIGHT)

bird_mask = pygame.mask.from_surface(bird_image)
pipe_mask = pygame.mask.from_surface(
    load_image(PIPE_IMAGE, PIPE_WIDTH, PIPE_HEIGHT)
)

pipes = []
score = 0
game_over = False

pipe_event = pygame.USEREVENT + 1
pygame.time.set_timer(pipe_event, pipe_spawn_time)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pipe_event and not game_over:
            create_pipe()

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                velocity_bird = -5

    if not game_over:
        update_game()

    draw()
    clock.tick(FPS)

pygame.quit()
