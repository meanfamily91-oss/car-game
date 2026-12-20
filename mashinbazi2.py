import pygame
import random
import sys

pygame.init()

# تنظیمات صفحه
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(".::Line Racer::.")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 40)

# رنگ‌ها
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (20, 115, 245)
RED = (230, 25, 25)
GRAY = (55, 58, 63)
GREEN = (42, 125, 70)

# جاده
ROAD_LEFT = 100
ROAD_WIDTH = 400
LANE_WIDTH = ROAD_WIDTH // 3

lanes = [
    100 + LANE_WIDTH // 2,
    100 + LANE_WIDTH + LANE_WIDTH // 2,
    100 + 2 * LANE_WIDTH + LANE_WIDTH // 2
]

# ماشین بازیکن
player_lane = 1
player_y = 550
player = pygame.Rect(0, player_y, 50, 90)

# موانع
obstacles = []
speed = 5
score = 0
spawn_timer = 0
game_over = False

def draw_text(text, x, y, color=WHITE):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))

def reset_game():
    global player_lane, obstacles, score, speed
    global spawn_timer, game_over

    player_lane = 1
    obstacles = []
    score = 0
    speed = 5
    spawn_timer = 0
    game_over = False

running = True

while running:

    clock.tick(60)

    # دریافت ورودی
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if not game_over:

                if event.key == pygame.K_LEFT:
                    player_lane = max(0, player_lane - 1)
                     
                     

                if event.key == pygame.K_RIGHT:
                    player_lane = min(2, player_lane + 1)
            
            elif event.key == pygame.K_r:
                reset_game()

    # به‌روزرسانی بازی
    if not game_over:

        player.centerx = lanes[player_lane]

        spawn_timer += 1

        if spawn_timer > 90:
            lane = random.randint(0, 2)

            obstacles.append(
                pygame.Rect(lanes[lane] - 25, -90, 50, 90)
            )

            spawn_timer = 0

        for obstacle in obstacles:
            obstacle.y += speed

            if player.colliderect(obstacle):
                game_over = True

            if obstacle.top > player.bottom and obstacle.top - speed <= player.bottom:
                score += 1

        obstacles = [
            obstacle for obstacle in obstacles
            if obstacle.y < HEIGHT
        ]

        speed = min(12, 5 + score // 10)

    # رسم پس‌زمینه
    screen.fill(GREEN)

    # رسم جاده
    pygame.draw.rect(
        screen, GRAY,
        (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT)
    )

    # خطوط جاده
    for x in (ROAD_LEFT + LANE_WIDTH,
              ROAD_LEFT + 2 * LANE_WIDTH):

        pygame.draw.line(
            screen, WHITE,
            (x, 0), (x, HEIGHT), 3
        )

    # رسم موانع
    for obstacle in obstacles:
        pygame.draw.rect(screen, RED, obstacle)

    # رسم ماشین بازیکن
    pygame.draw.rect(screen, BLUE, player)

    # نمایش امتیاز
    draw_text("SCORE: " + str(score), 20, 20)

    # صفحه پایان بازی
    if game_over:

        draw_text("GAME OVER", 200, 280, RED)
        draw_text("SCORE: " + str(score), 220, 330)
        draw_text("PRESS R TO RESTART", 140, 390, WHITE)

    pygame.display.update()

pygame.quit()
sys.exit()
