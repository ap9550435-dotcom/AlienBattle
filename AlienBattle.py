import pygame
import random
import math

pygame.init()

# -------------------------
# SCREEN
# -------------------------
WIDTH = 800
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Battle")

clock = pygame.time.Clock()

# -------------------------
# FONTS
# -------------------------
font = pygame.font.Font(None, 30)
big_font = pygame.font.Font(None, 55)

# -------------------------
# COLORS
# -------------------------
WHITE = (255, 255, 255)
BLACK = (8, 8, 18)
GREEN = (20, 220, 50)
RED = (230, 40, 40)
YELLOW = (255, 230, 0)
GRAY = (90, 90, 90)
BLUE = (40, 100, 230)
PURPLE = (170, 40, 220)
ORANGE = (240, 130, 20)
CYAN = (20, 220, 220)

# -------------------------
# SPACE STARS
# -------------------------
stars = []

for i in range(100):
    stars.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 3)
    ])

# -------------------------
# CHARACTER SELECTION
# -------------------------
characters = [
    ("SPEEDON", "FAST"),
    ("ROCKOR", "HIGH HP"),
    ("VOLTIX", "POWER"),
    ("SHADOWIX", "SPECIAL")
]

selected_character = 0

# -------------------------
# PLAYER
# -------------------------
player_x = 100
player_y = 220

player_w = 40
player_h = 40

speed = 5

health = 100
max_health = 100

# -------------------------
# LEVEL
# -------------------------
level = 1
score = 0

enemy_limit = 3
enemies_defeated = 0

# -------------------------
# BULLETS
# -------------------------
max_bullets = 10
bullets = max_bullets

bullet_speed = 9

player_bullets = []

# -------------------------
# ENEMY
# -------------------------
enemy_x = 650
enemy_y = 220

enemy_w = 45
enemy_h = 45

enemy_max_hp = 2
enemy_hp = 2

enemy_speed = 1.5

enemy_colors = [
    RED,
    BLUE,
    PURPLE,
    ORANGE,
    CYAN
]

# -------------------------
# GAME STATES
# -------------------------
game_state = "select"

running = True

# -------------------------
# TOUCH BUTTONS
# -------------------------
up_button = pygame.Rect(60, 350, 80, 55)
left_button = pygame.Rect(10, 410, 80, 55)
right_button = pygame.Rect(100, 410, 80, 55)
down_button = pygame.Rect(60, 470, 80, 25)

shoot_button = pygame.Rect(650, 410, 130, 55)
reload_button = pygame.Rect(500, 410, 130, 55)

# -------------------------
# FUNCTIONS
# -------------------------

def reset_enemy():

    global enemy_x
    global enemy_y
    global enemy_hp

    enemy_x = random.randint(450, 730)
    enemy_y = random.randint(100, 350)

    enemy_hp = enemy_max_hp


def draw_space():

    screen.fill(BLACK)

    for star in stars:

        pygame.draw.circle(
            screen,
            WHITE,
            (star[0], star[1]),
            star[2]
        )


def draw_player():

    # Body
    pygame.draw.rect(
        screen,
        GREEN,
        (player_x, player_y, player_w, player_h)
    )

    # Gun
    pygame.draw.rect(
        screen,
        GRAY,
        (player_x + 35, player_y + 15, 28, 10)
    )


def draw_enemy():

    color = enemy_colors[(level - 1) % len(enemy_colors)]

    # Enemy body
    pygame.draw.rect(
        screen,
        color,
        (enemy_x, enemy_y, enemy_w, enemy_h)
    )

    # Enemy HP background
    pygame.draw.rect(
        screen,
        GRAY,
        (enemy_x, enemy_y - 12, enemy_w, 7)
    )

    # Enemy HP
    pygame.draw.rect(
        screen,
        RED,
        (
            enemy_x,
            enemy_y - 12,
            int(enemy_w * enemy_hp / enemy_max_hp),
            7
        )
    )


def draw_ui():

    # Character
    text = font.render(
        "Alien: " + characters[selected_character][0],
        True,
        WHITE
    )

    screen.blit(text, (20, 15))

    # Level
    text = font.render(
        "LEVEL: " + str(level),
        True,
        WHITE
    )

    screen.blit(text, (330, 15))

    # HP text
    text = font.render(
        "HP: " + str(health),
        True,
        WHITE
    )

    screen.blit(text, (20, 50))

    # HP bar background
    pygame.draw.rect(
        screen,
        GRAY,
        (20, 80, 200, 20)
    )

    # HP bar
    pygame.draw.rect(
        screen,
        GREEN,
        (
            20,
            80,
            max(0, int(200 * health / max_health)),
            20
        )
    )

    # Bullets
    text = font.render(
        "Bullets: " + str(bullets),
        True,
        WHITE
    )

    screen.blit(text, (20, 110))

    # Score
    text = font.render(
        "Score: " + str(score),
        True,
        WHITE
    )

    screen.blit(text, (20, 140))


def draw_buttons():

    pygame.draw.rect(screen, GRAY, up_button)
    pygame.draw.rect(screen, GRAY, left_button)
    pygame.draw.rect(screen, GRAY, right_button)

    pygame.draw.rect(screen, GRAY, shoot_button)
    pygame.draw.rect(screen, GRAY, reload_button)

    up_text = font.render("^", True, WHITE)
    left_text = font.render("<", True, WHITE)
    right_text = font.render(">", True, WHITE)

    shoot_text = font.render("SHOOT", True, WHITE)
    reload_text = font.render("RELOAD", True, WHITE)

    screen.blit(
        up_text,
        (up_button.centerx - 8, up_button.centery - 15)
    )

    screen.blit(
        left_text,
        (left_button.centerx - 8, left_button.centery - 15)
    )

    screen.blit(
        right_text,
        (right_button.centerx - 8, right_button.centery - 15)
    )

    screen.blit(
        shoot_text,
        (shoot_button.x + 25, shoot_button.y + 15)
    )

    screen.blit(
        reload_text,
        (reload_button.x + 15, reload_button.y + 15)
    )


def shoot():

    global bullets

    if bullets > 0:

        bullet = pygame.Rect(
            player_x + 60,
            player_y + 18,
            10,
            5
        )

        player_bullets.append(bullet)

        bullets -= 1


def reload():

    global bullets

    bullets = max_bullets


def level_up():

    global level
    global enemy_limit
    global enemies_defeated
    global enemy_speed
    global enemy_max_hp
    global enemy_hp

    level += 1

    enemies_defeated = 0

    enemy_limit += 2

    enemy_speed += 0.4

    # हर level के बाद enemy ज्यादा मजबूत
    if level >= 3:
        enemy_max_hp = 2

    enemy_hp = enemy_max_hp


# -------------------------
# MAIN LOOP
# -------------------------

while running:

    clock.tick(60)

    # =========================
    # CHARACTER SELECT
    # =========================

    if game_state == "select":

        screen.fill((15, 15, 28))

        title = big_font.render(
            "CHOOSE YOUR ALIEN",
            True,
            WHITE
        )

        screen.blit(
            title,
            (WIDTH // 2 - title.get_width() // 2, 50)
        )

        buttons = []

        for i in range(4):

            rect = pygame.Rect(
                40 + i * 190,
                150,
                160,
                130
            )

            buttons.append(rect)

            pygame.draw.rect(
                screen,
                enemy_colors[i],
                rect
            )

            name = font.render(
                characters[i][0],
                True,
                WHITE
            )

            ability = font.render(
                characters[i][1],
                True,
                WHITE
            )

            screen.blit(
                name,
                (
                    rect.centerx - name.get_width() // 2,
                    rect.y + 35
                )
            )

            screen.blit(
                ability,
                (
                    rect.centerx - ability.get_width() // 2,
                    rect.y + 75
                )
            )

        selected = font.render(
            "Selected: " + characters[selected_character][0],
            True,
            YELLOW
        )

        screen.blit(
            selected,
            (
                WIDTH // 2 - selected.get_width() // 2,
                320
            )
        )

        start_text = font.render(
            "TAP YOUR ALIEN TO START",
            True,
            WHITE
        )

        screen.blit(
            start_text,
            (
                WIDTH // 2 - start_text.get_width() // 2,
                380
            )
        )

        pygame.display.flip()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:

                mx, my = event.pos

                for i in range(4):

                    if buttons[i].collidepoint(mx, my):

                        selected_character = i

                        # Character abilities
                        if i == 0:
                            speed = 7

                        elif i == 1:
                            speed = 4
                            max_health = 130
                            health = max_health

                        elif i == 2:
                            speed = 5

                        elif i == 3:
                            speed = 6

                        game_state = "game"

    # =========================
    # GAME
    # =========================

    elif game_state == "game":

        draw_space()

        # -------------------------
        # EVENTS
        # -------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    shoot()

                if event.key == pygame.K_r:
                    reload()

        # -------------------------
        # TOUCH
        # -------------------------

        mouse_pressed = pygame.mouse.get_pressed()[0]

        if mouse_pressed:

            mx, my = pygame.mouse.get_pos()

            if up_button.collidepoint(mx, my):
                player_y -= speed

            if left_button.collidepoint(mx, my):
                player_x -= speed

            if right_button.collidepoint(mx, my):
                player_x += speed

            if shoot_button.collidepoint(mx, my):
                shoot()

            if reload_button.collidepoint(mx, my):
                reload()

        # -------------------------
        # KEYBOARD
        # -------------------------

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player_x -= speed

        if keys[pygame.K_RIGHT]:
            player_x += speed

        if keys[pygame.K_UP]:
            player_y -= speed

        if keys[pygame.K_DOWN]:
            player_y += speed

        # -------------------------
        # PLAYER LIMIT
        # -------------------------

        player_x = max(0, min(WIDTH - player_w, player_x))
        player_y = max(0, min(HEIGHT - 100, player_y))

        # -------------------------
        # ENEMY MOVEMENT
        # -------------------------

        if enemy_x > player_x:
            enemy_x -= enemy_speed

        elif enemy_x < player_x:
            enemy_x += enemy_speed

        if enemy_y > player_y:
            enemy_y -= enemy_speed

        elif enemy_y < player_y:
            enemy_y += enemy_speed

        # -------------------------
        # PLAYER BULLETS
        # -------------------------

        for bullet in player_bullets[:]:

            bullet.x += bullet_speed

            # Bullet out of screen
            if bullet.x > WIDTH:

                player_bullets.remove(bullet)
                continue

            enemy_rect = pygame.Rect(
                enemy_x,
                enemy_y,
                enemy_w,
                enemy_h
            )

            if bullet.colliderect(enemy_rect):

                if bullet in player_bullets:
                    player_bullets.remove(bullet)

                enemy_hp -= 1

                # Enemy killed
                if enemy_hp <= 0:

                    score += 1
                    enemies_defeated += 1

                    reset_enemy()

                    # Level complete
                    if enemies_defeated >= enemy_limit:

                        level_up()

        # -------------------------
        # ENEMY TOUCH PLAYER
        # -------------------------

        player_rect = pygame.Rect(
            player_x,
            player_y,
            player_w,
            player_h
        )

        enemy_rect = pygame.Rect(
            enemy_x,
            enemy_y,
            enemy_w,
            enemy_h
        )

        if player_rect.colliderect(enemy_rect):

            health -= 10

            reset_enemy()

            # Game Over
            if health <= 0:

                game_state = "gameover"

        # -------------------------
        # DRAW
        # -------------------------

        draw_player()

        draw_enemy()

        # Bullets
        for bullet in player_bullets:

            pygame.draw.rect(
                screen,
                YELLOW,
                bullet
            )

        draw_ui()

        draw_buttons()

        pygame.display.flip()

    # =========================
    # GAME OVER
    # =========================

    elif game_state == "gameover":

        screen.fill(BLACK)

        game_over = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(
            game_over,
            (
                WIDTH // 2 - game_over.get_width() // 2,
                150
            )
        )

        score_text = font.render(
            "Score: " + str(score),
            True,
            WHITE
        )

        screen.blit(
            score_text,
            (
                WIDTH // 2 - score_text.get_width() // 2,
                230
            )
        )

        restart = font.render(
            "TAP SCREEN TO RESTART",
            True,
            YELLOW
        )

        screen.blit(
            restart,
            (
                WIDTH // 2 - restart.get_width() // 2,
                300
            )
        )

        pygame.display.flip()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:

                # Reset
                player_x = 100
                player_y = 220

                health = max_health

                level = 1
                score = 0

                enemy_limit = 3
                enemies_defeated = 0

                enemy_speed = 1.5
                enemy_max_hp = 2
                enemy_hp = 2

                bullets = max_bullets
                player_bullets.clear()

                reset_enemy()

                game_state = "game"


pygame.quit()