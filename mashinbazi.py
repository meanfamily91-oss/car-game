import pygame
import random
import sys

# ==================================================
# 1. GAME SETTINGS
# ==================================================

pygame.init()

WIDTH = 1000
HEIGHT = 1000
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("LANE RACER")

clock = pygame.time.Clock()

# Fonts
font_small = pygame.font.Font(None, 34)
font_medium = pygame.font.Font(None, 54)
font_large = pygame.font.Font(None, 112)

# Colors
WHITE = (255, 255, 255)
BLACK = (15, 15, 15)
RED = (230, 25, 25)
BLUE = (20, 115, 245)
YELLOW = (255, 205, 45)
ROAD = (55, 58, 63)
GRASS = (42, 125, 70)
GRASS_DARK = (34, 105, 59)

# ==================================================
# 2. ROAD SETTINGS
# ==================================================

ROAD_LEFT = 140
ROAD_WIDTH = 720
ROAD_RIGHT = ROAD_LEFT + ROAD_WIDTH

LANE_COUNT = 3
LANE_WIDTH = ROAD_WIDTH // LANE_COUNT

LANE_CENTERS = [
    ROAD_LEFT + LANE_WIDTH // 2,
    ROAD_LEFT + LANE_WIDTH + LANE_WIDTH // 2,
    ROAD_LEFT + 2 * LANE_WIDTH + LANE_WIDTH // 2
]

# ==================================================
# 3. PLAYER SETTINGS
# ==================================================

PLAYER_WIDTH = 76
PLAYER_HEIGHT = 142

PLAYER_Y = 805

player_lane = 1

player_rect = pygame.Rect(
    0, PLAYER_Y,
    PLAYER_WIDTH,
    PLAYER_HEIGHT
)

# ==================================================
# 4. OBSTACLE SETTINGS
# ==================================================

BARRIER_WIDTH = 166
BARRIER_HEIGHT = 76

obstacles = []

START_SPEED = 330
speed = START_SPEED

SPAWN_INTERVAL = 1.55
spawn_timer = 0

# ==================================================
# 5. GAME VARIABLES
# ==================================================

score = 0
game_over = False

road_scroll = 0
game_time = 0

# ==================================================
# 6. DRAW TEXT
# ==================================================

def draw_text(text, font, color, x, y):

    image = font.render(text, True, color)

    rect = image.get_rect(center=(x, y))

    screen.blit(image, rect)


# ==================================================
# 7. DRAW GAME ICON
# ==================================================

def draw_icon(x, y):

    pygame.draw.circle(
        screen, BLACK,
        (x, y), 34
    )

    pygame.draw.circle(
        screen, YELLOW,
        (x, y), 30
    )

    pygame.draw.circle(
        screen, WHITE,
        (x, y), 24, 2
    )

    # Flag pole
    pygame.draw.line(
        screen, WHITE,
        (x - 15, y + 19),
        (x - 15, y - 20), 4
    )

    # Checkered flag
    square = 8

    for row in range(3):

        for col in range(4):

            color = (
                WHITE if (row + col) % 2 == 0
                else BLACK
            )

            pygame.draw.rect(
                screen,
                color,
                (
                    x - 12 + col * square,
                    y - 20 + row * square,
                    square,
                    square
                )
            )


# ==================================================
# 8. DRAW PLAYER CAR
# ==================================================

def draw_car(x, y):

    # Wheels
    for wheel_y in (y + 27, y + 99):

        pygame.draw.rect(
            screen, BLACK,
            (x - 43, wheel_y, 15, 34),
            border_radius=5
        )

        pygame.draw.rect(
            screen, BLACK,
            (x + 28, wheel_y, 15, 34),
            border_radius=5
        )

    # Car body
    body = pygame.Rect(
        x - 36, y,
        72, PLAYER_HEIGHT
    )

    pygame.draw.rect(
        screen, (8, 45, 110),
        body.inflate(5, 4),
        border_radius=21
    )

    pygame.draw.rect(
        screen, BLUE,
        body,
        border_radius=19
    )

    # Front hood
    pygame.draw.polygon(
        screen,
        (45, 155, 255),
        [
            (x - 27, y + 12),
            (x - 19, y + 4),
            (x + 19, y + 4),
            (x + 27, y + 12),
            (x + 23, y + 49),
            (x - 23, y + 49)
        ]
    )

    # Headlights
    pygame.draw.rect(
        screen, WHITE,
        (x - 31, y + 12, 10, 18),
        border_radius=4
    )

    pygame.draw.rect(
        screen, WHITE,
        (x + 21, y + 12, 10, 18),
        border_radius=4
    )

    # Front window
    pygame.draw.rect(
        screen, (22, 39, 58),
        (x - 27, y + 48, 54, 37),
        border_radius=10
    )

    # Rear window
    pygame.draw.rect(
        screen, (25, 42, 58),
        (x - 26, y + 94, 52, 27),
        border_radius=7
    )

    # Rear lights
    pygame.draw.rect(
        screen, RED,
        (x - 30, y + 124, 12, 8),
        border_radius=3
    )

    pygame.draw.rect(
        screen, RED,
        (x + 18, y + 124, 12, 8),
        border_radius=3
    )


# ==================================================
# 9. DRAW JERSEY BARRIER
# ==================================================

def draw_barrier(x, y):

    base = pygame.Rect(
        x - BARRIER_WIDTH // 2,
        y,
        BARRIER_WIDTH,
        BARRIER_HEIGHT
    )

    # Shadow
    pygame.draw.rect(
        screen, BLACK,
        (base.x + 5, base.y + 7,
         base.width, base.height),
        border_radius=10
    )

    # Concrete base
    pygame.draw.rect(
        screen, (115, 116, 112),
        base,
        border_radius=9
    )

    pygame.draw.rect(
        screen, (185, 184, 173),
        (
            base.x + 5,
            base.y + 5,
            base.width - 10,
            48
        ),
        border_radius=6
    )

    # Red and white diagonal stripes
    face = pygame.Surface(
        (base.width - 10, 43)
    )

    face.fill((225, 222, 207))

    fw, fh = face.get_size()

    for start in range(-fh, fw + fh, 42):

        pygame.draw.polygon(
            face,
            (205, 35, 32),
            [
                (start, 0),
                (start + 20, 0),
                (start - 8, fh),
                (start - 28, fh)
            ]
        )

    screen.blit(
        face,
        (base.x + 5, base.y + 8)
    )

    # Border
    pygame.draw.rect(
        screen, (65, 65, 62),
        base, 3,
        border_radius=9
    )

    # Details
    pygame.draw.circle(
        screen, BLACK,
        (base.x + 19, base.y + 17), 5
    )

    pygame.draw.circle(
        screen, BLACK,
        (base.right - 19, base.y + 17), 5
    )


# ==================================================
# 10. DRAW ROAD AND BACKGROUND
# ==================================================

def draw_background():

    screen.fill(GRASS)

    # Grass texture
    for row in range(-40, HEIGHT + 40, 80):

        y = (
            row + int(road_scroll * 0.35)
        ) % (HEIGHT + 80) - 40

        pygame.draw.line(
            screen, GRASS_DARK,
            (20, y), (115, y + 20), 3
        )

        pygame.draw.line(
            screen, GRASS_DARK,
            (885, y + 15), (980, y), 3
        )

    # Road
    pygame.draw.rect(
        screen, ROAD,
        (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT)
    )

    # Road borders
    pygame.draw.rect(
        screen, WHITE,
        (ROAD_LEFT - 10, 0, 10, HEIGHT)
    )

    pygame.draw.rect(
        screen, WHITE,
        (ROAD_RIGHT, 0, 10, HEIGHT)
    )

    # Lane separators
    dash_height = 58
    gap = 42

    offset = int(road_scroll) % (dash_height + gap)

    for separator_x in (
        ROAD_LEFT + LANE_WIDTH,
        ROAD_LEFT + 2 * LANE_WIDTH
    ):

        y = -dash_height + offset

        while y < HEIGHT:

            pygame.draw.rect(
                screen, WHITE,
                (
                    separator_x - 4,
                    y,
                    8,
                    dash_height
                ),
                border_radius=3
            )

            y += dash_height + gap


# ==================================================
# 11. CREATE OBSTACLE
# ==================================================

def create_obstacle():

    # Only one lane is blocked in each obstacle wave.
    return {
        "lane": random.randrange(3),
        "y": -BARRIER_HEIGHT - 10,
        "scored": False
    }


# ==================================================
# 12. RESET GAME
# ==================================================

def reset_game():

    global player_lane
    global obstacles
    global score
    global game_over
    global road_scroll
    global spawn_timer
    global game_time
    global speed

    player_lane = 1

    obstacles = []

    score = 0

    game_over = False

    road_scroll = 0

    spawn_timer = 0

    game_time = 0

    speed = START_SPEED


# ==================================================
# 13. MAIN GAME LOOP
# ==================================================

running = True

while running:

    dt = clock.tick(FPS) / 1000.0

    dt = min(dt, 0.05)

    # --------------------------------------------------
    # INPUT
    # --------------------------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                running = False

            elif not game_over:

                # Move one lane left
                if event.key in (
                    pygame.K_LEFT,
                    pygame.K_a
                ):

                    player_lane = max(
                        0, player_lane - 1
                    )

                # Move one lane right
                elif event.key in (
                    pygame.K_RIGHT,
                    pygame.K_d
                ):

                    player_lane = min(
                        2, player_lane + 1
                    )

            elif event.key == pygame.K_r:

                reset_game()

    # --------------------------------------------------
    # UPDATE GAME
    # --------------------------------------------------

    if not game_over:

        game_time += dt

        speed = START_SPEED + min(
            game_time * 5, 260
        )

        road_scroll += speed * dt

        spawn_timer += dt

        current_interval = max(
            0.85,
            SPAWN_INTERVAL - game_time * 0.006
        )

        if spawn_timer >= current_interval:

            spawn_timer -= current_interval

            obstacles.append(create_obstacle())

        # Player position
        player_x = LANE_CENTERS[player_lane]

        player_rect.centerx = player_x

        player_rect.y = PLAYER_Y

        # Update obstacles
        for obstacle in obstacles:

            obstacle["y"] += speed * dt

            barrier_rect = pygame.Rect(
                LANE_CENTERS[obstacle["lane"]]
                - BARRIER_WIDTH // 2,

                int(obstacle["y"]),

                BARRIER_WIDTH,
                BARRIER_HEIGHT
            )

            # Collision detection
            if player_rect.colliderect(barrier_rect):

                game_over = True

            # Add score after passing the obstacle
            if (
                not obstacle["scored"]
                and barrier_rect.top > player_rect.bottom
            ):

                obstacle["scored"] = True

                score += 1

        # Remove off-screen obstacles
        obstacles = [
            item for item in obstacles
            if item["y"] < HEIGHT + BARRIER_HEIGHT
        ]

    # --------------------------------------------------
    # DRAW GAME
    # --------------------------------------------------

    draw_background()

    # Draw obstacles
    for obstacle in obstacles:

        draw_barrier(
            LANE_CENTERS[obstacle["lane"]],
            obstacle["y"]
        )

    # Draw player
    draw_car(
        LANE_CENTERS[player_lane],
        PLAYER_Y
    )

    # --------------------------------------------------
    # SCORE PANEL
    # --------------------------------------------------

    pygame.draw.rect(
        screen, (15, 18, 25),
        (0, 0, WIDTH, 92)
    )

    draw_icon(55, 46)

    draw_text(
        f"SCORE: {score}",
        font_medium,
        WHITE,
        220, 46
    )

    draw_text(
        "LEFT / RIGHT - CHANGE LANE",
        font_small,
        WHITE,
        760, 46
    )

    # --------------------------------------------------
    # GAME OVER SCREEN
    # --------------------------------------------------

    if game_over:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 175))

        screen.blit(overlay, (0, 0))

        draw_text(
            "GAME OVER",
            font_large,
            RED,
            WIDTH // 2,
            HEIGHT // 2 - 80
        )

        draw_text(
            f"FINAL SCORE: {score}",
            font_medium,
            WHITE,
            WIDTH // 2,
            HEIGHT // 2 + 10
        )

        draw_text(
            "PRESS R TO RESTART",
            font_medium,
            YELLOW,
            WIDTH // 2,
            HEIGHT // 2 + 95
        )

        draw_text(
            "PRESS ESC TO QUIT",
            font_small,
            WHITE,
            WIDTH // 2,
            HEIGHT // 2 + 150
        )

    # --------------------------------------------------
    # UPDATE DISPLAY
    # --------------------------------------------------

    pygame.display.flip()


# ==================================================
# 14. EXIT GAME
# ==================================================

pygame.quit()

sys.exit()



#امکانات بازی

#قابلیت| توضیحات
#اندازه صفحه| ۱۰۰۰×۱۰۰۰
#تعداد لاین| ۳
#ماشین| آبی، نمای بالا
#موانع| نیوجرسی قرمز و سفید
#کنترل| چپ و راست
#امتیاز| یک امتیاز برای عبور از هر مانع
#برخورد| نمایش GAME OVER قرمز
#شروع مجدد| کلید R
#خروج| کلید ESC

#نکته: در هر موج مانع، فقط یک لاین مسدود می‌شود و دو لاین دیگر باز می‌مانند. تمام اجزای گرافیکی هم داخل کد ساخته شده‌اند.
