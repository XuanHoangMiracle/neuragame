import pygame
import random
import os


pygame.init()

WIDTH, HEIGHT = 400, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neura Game")

PLAYER_SIZE = 40
PLAYER_SPEED = 7
ENEMY_SIZE = 40
ENEMY_SPEED = 4

RED = (255, 0, 0)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)

BULLET_SIZE = 10
BULLET_SPEED = 10
bullets = [] 


player_img = pygame.image.load(os.path.join('assets', 'neura.png'))
player_img = pygame.transform.scale(player_img, (PLAYER_SIZE, PLAYER_SIZE))

player_x = WIDTH // 2 - PLAYER_SIZE // 2
player_y = HEIGHT - PLAYER_SIZE - 10

enemies = []
for i in range(4):
	x = random.randint(0, WIDTH - ENEMY_SIZE)
	y = random.randint(-300, -ENEMY_SIZE)
	enemies.append([x, y])

clock = pygame.time.Clock()
score = 0
font = pygame.font.SysFont(None, 32)
running = True

def draw_window():
    WIN.fill(BLACK)
    WIN.blit(player_img, (player_x, player_y))
    for ex, ey in enemies:
        pygame.draw.rect(WIN, RED, (ex, ey, ENEMY_SIZE, ENEMY_SIZE))
    for bullet in bullets:
        pygame.draw.circle(WIN, BLUE, (bullet[0] + BULLET_SIZE // 2, bullet[1] + BULLET_SIZE // 2), BULLET_SIZE // 2)
    score_text = font.render(f"Score: {score}", True, YELLOW)
    WIN.blit(score_text, (10, 10))
    pygame.display.update()

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet_x = player_x + PLAYER_SIZE // 2 - BULLET_SIZE // 2
                bullet_y = player_y
                bullets.append([bullet_x, bullet_y])

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT] and player_x < WIDTH - PLAYER_SIZE:
        player_x += PLAYER_SPEED

    for bullet in bullets[:]: 
        bullet[1] -= BULLET_SPEED
        if bullet[1] < -BULLET_SIZE:
            bullets.remove(bullet)
            continue
        bullet_rect = pygame.Rect(bullet[0], bullet[1], BULLET_SIZE, BULLET_SIZE)
        for i, (ex, ey) in enumerate(enemies):
            enemy_rect = pygame.Rect(ex, ey, ENEMY_SIZE, ENEMY_SIZE)
            if bullet_rect.colliderect(enemy_rect):
                if bullet in bullets:
                    bullets.remove(bullet)
                enemies[i][0] = random.randint(0, WIDTH - ENEMY_SIZE)
                enemies[i][1] = random.randint(-150, -ENEMY_SIZE)
                score += 2 
                break

    for i in range(len(enemies)):
        enemies[i][1] += ENEMY_SPEED
        if enemies[i][1] > HEIGHT:
            enemies[i][0] = random.randint(0, WIDTH - ENEMY_SIZE)
            enemies[i][1] = random.randint(-150, -ENEMY_SIZE)
            score += 1

    player_rect = pygame.Rect(player_x, player_y, PLAYER_SIZE, PLAYER_SIZE)
    for ex, ey in enemies:
        enemy_rect = pygame.Rect(ex, ey, ENEMY_SIZE, ENEMY_SIZE)
        if player_rect.colliderect(enemy_rect):
            running = False

    draw_window()

WIN.fill(BLACK)
game_over_text = font.render(f"Game Over! Score: {score}", True, RED)
WIN.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2))
pygame.display.update()
pygame.time.wait(2000)
pygame.quit()
