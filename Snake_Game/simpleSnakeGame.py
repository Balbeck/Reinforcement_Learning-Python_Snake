import pygame
import random

pygame.init()

# Fenêtre
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

# Couleurs
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Paramètres
block_size = 20
clock = pygame.time.Clock()

snake = [(100, 100)]
direction = (block_size, 0)
food = (random.randrange(0, WIDTH, block_size),
        random.randrange(0, HEIGHT, block_size))

running = True
while running:
    clock.tick(10)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = (0, -block_size)
            elif event.key == pygame.K_DOWN:
                direction = (0, block_size)
            elif event.key == pygame.K_LEFT:
                direction = (-block_size, 0)
            elif event.key == pygame.K_RIGHT:
                direction = (block_size, 0)

    # Déplacement
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, head)

    # Manger
    if head == food:
        food = (random.randrange(0, WIDTH, block_size),
                random.randrange(0, HEIGHT, block_size))
    else:
        snake.pop()

    # Collision
    if (head in snake[1:] or
        head[0] < 0 or head[0] >= WIDTH or
        head[1] < 0 or head[1] >= HEIGHT):
        running = False

    # Dessin
    screen.fill(BLACK)
    for segment in snake:
        pygame.draw.rect(screen, GREEN, (*segment, block_size, block_size))
    pygame.draw.rect(screen, RED, (*food, block_size, block_size))
    pygame.display.flip()

pygame.quit()
