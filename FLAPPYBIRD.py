import pygame
import random

pygame.init()

# Screen
WIDTH = 1000
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Flappy Bird")

# Colors
WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)

# Bird
bird_x = 100
bird_y = 300
bird_radius = 20

bird_velocity = 0
gravity = 0.5
jump = -8

# Pipes
pipe_width = 70
pipe_gap = 150

pipes = []

for i in range(3):

    pipe_x = 400 + i * 200

    pipe_height = random.randint(100, 400)

    pipes.append([pipe_x, pipe_height])

# Clock
clock = pygame.time.Clock()

score = 0

running = True

while running:

    clock.tick(60)

    screen.fill(BLUE)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                bird_velocity = jump

    # Bird physics
    bird_velocity += gravity
    bird_y += bird_velocity

    # Draw bird
    pygame.draw.circle(
        screen,
        WHITE,
        (bird_x, int(bird_y)),
        bird_radius
    )

    # Pipes
    for pipe in pipes:

        pipe[0] -= 3

        # Reset pipes
        if pipe[0] < -pipe_width:

            pipe[0] = WIDTH
            pipe[1] = random.randint(100, 400)

            score += 1

        # Top pipe
        pygame.draw.rect(
            screen,
            GREEN,
            (pipe[0], 0, pipe_width, pipe[1])
        )

        # Bottom pipe
        pygame.draw.rect(
            screen,
            GREEN,
            (
                pipe[0],
                pipe[1] + pipe_gap,
                pipe_width,
                HEIGHT
            )
        )

        # Collision detection
        if (
            bird_x + bird_radius > pipe[0]
            and bird_x - bird_radius < pipe[0] + pipe_width
        ):

            if (
                bird_y - bird_radius < pipe[1]
                or bird_y + bird_radius > pipe[1] + pipe_gap
            ):

                running = False

    # Ground collision
    if bird_y > HEIGHT or bird_y < 0:
        running = False

    # Score display
    font = pygame.font.SysFont(None, 40)

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
