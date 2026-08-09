import pygame
import random
import sys

pygame.init()

# Screen
WIDTH = 500
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

# Colors
SKY = (135, 206, 235)
GREEN = (0, 180, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fonts
font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 35)

# Bird
bird_x = 100
bird_y = 300
bird_radius = 18

gravity = 0.5
velocity = 0
jump_strength = -9

# Pipes
pipe_width = 70
pipe_gap = 180
pipe_speed = 3

pipes = []

def create_pipe():
    gap_y = random.randint(150, 500)

    top_pipe = pygame.Rect(
        WIDTH,
        0,
        pipe_width,
        gap_y - pipe_gap // 2
    )

    bottom_pipe = pygame.Rect(
        WIDTH,
        gap_y + pipe_gap // 2,
        pipe_width,
        HEIGHT
    )

    return top_pipe, bottom_pipe


# First pipe
pipes.append(create_pipe())

score = 0
game_over = False


def reset_game():
    global bird_y, velocity, pipes, score, game_over

    bird_y = 300
    velocity = 0
    pipes = [create_pipe()]
    score = 0
    game_over = False


# Game loop
while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Jump
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                velocity = jump_strength

            # Restart
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:

        # Gravity
        velocity += gravity
        bird_y += velocity

        # Bird rectangle
        bird_rect = pygame.Rect(
            bird_x - bird_radius,
            int(bird_y) - bird_radius,
            bird_radius * 2,
            bird_radius * 2
        )

        # Move pipes
        for pipe_pair in pipes:

            top_pipe, bottom_pipe = pipe_pair

            top_pipe.x -= pipe_speed
            bottom_pipe.x -= pipe_speed

        # Add new pipe
        if pipes[-1][0].x < WIDTH - 250:
            pipes.append(create_pipe())

        # Remove old pipes
        if pipes[0][0].right < 0:
            pipes.pop(0)

        # Collision detection
        for top_pipe, bottom_pipe in pipes:

            if bird_rect.colliderect(top_pipe) or bird_rect.colliderect(bottom_pipe):
                game_over = True

            # Score
            if top_pipe.right == bird_x:
                score += 1

        # Hit ground or ceiling
        if bird_y - bird_radius <= 0 or bird_y + bird_radius >= HEIGHT:
            game_over = True

    # Drawing
    screen.fill(SKY)

    # Draw pipes
    for top_pipe, bottom_pipe in pipes:
        pygame.draw.rect(screen, GREEN, top_pipe)
        pygame.draw.rect(screen, GREEN, bottom_pipe)

    # Draw bird
    pygame.draw.circle(
        screen,
        YELLOW,
        (bird_x, int(bird_y)),
        bird_radius
    )

    # Score
    score_text = font.render(str(score), True, WHITE)
    screen.blit(
        score_text,
        (WIDTH // 2 - score_text.get_width() // 2, 30)
    )

    # Game over screen
    if game_over:

        game_text = font.render(
            "GAME OVER",
            True,
            BLACK
        )

        restart_text = small_font.render(
            "Press R to Restart",
            True,
            BLACK
        )

        screen.blit(
            game_text,
            (
                WIDTH // 2 - game_text.get_width() // 2,
                HEIGHT // 2 - 40
            )
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2 + 20
            )
        )

    pygame.display.update()
    clock.tick(60)