import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Арканоид")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)



paddle_width = 100
paddle_height = 20
paddle_x = (WIDTH - paddle_width) // 2
paddle_y = HEIGHT - paddle_height - 10
paddle_speed = 10

ball_radius = 10
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_dx = random.choice([-5, 5])
ball_dy = -5

brick_width = 70
brick_height = 30
brick_columns = 10
brick_rows = 5
bricks = []

for row in range(brick_rows):
    for col in range(brick_columns):
        brick_x = col * (brick_width + 5) + 35
        brick_y = row * (brick_height + 5) + 50
        bricks.append(pygame.Rect(brick_x, brick_y, brick_width, brick_height))


clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and paddle_x > 0:
        paddle_x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle_x < WIDTH - paddle_width:
        paddle_x += paddle_speed

    ball_x += ball_dx
    ball_y += ball_dy

    if ball_x <= ball_radius or ball_x >= WIDTH - ball_radius:
            ball_dx *= -1
    if ball_y <= ball_radius:
            ball_dy *= -1

    paddle_rect = pygame.Rect(paddle_x, paddle_y, paddle_width, paddle_height)
    ball_rect = pygame.Rect(ball_x - ball_radius, ball_y - ball_radius,
                            ball_radius * 2, ball_radius * 2)
    if paddle_rect.colliderect(ball_rect):
        ball_dy *= -1
        ball_dx += random.uniform(-1, 1)

    for brick in bricks[:]:
        if ball_rect.colliderect(brick):
            bricks.remove(brick)
            ball_dy *= -1
            break

    if ball_y > HEIGHT:
        print("Игра окончена!")
        running = False

    if not bricks:
        print("Вы победили!")
        running = False


    screen.fill((0, 0, 0))  

    pygame.draw.rect(screen, BLUE, (paddle_x, paddle_y,
                        paddle_width, paddle_height))

    pygame.draw.circle(screen, WHITE, (int(ball_x), int(ball_y)), ball_radius)

    for brick in bricks:
        pygame.draw.rect(screen, GREEN, brick)
    pygame.display.flip()
    clock.tick(60)  

pygame.quit()
sys.exit()
