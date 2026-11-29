
import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Game settings
WIDTH = 800
HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Falling Apples")

clock = pygame.time.Clock()

# Colours
SKY = (135, 206, 235)
GREEN = (50, 160, 70)
RED = (220, 40, 40)
BROWN = (130, 80, 35)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fonts
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 55)

# Basket
basket_width = 100
basket_height = 30

basket = pygame.Rect(
    WIDTH // 2 - basket_width // 2,
    HEIGHT - 75,
    basket_width,
    basket_height
)

basket_speed = 7

# Apple
apple_size = 25

apple = pygame.Rect(
    random.randint(0, WIDTH - apple_size),
    0,
    apple_size,
    apple_size
)

apple_speed = 4

# Game variables
score = 0
lives = 3
game_over = False


def reset_apple():
    apple.x = random.randint(0, WIDTH - apple_size)
    apple.y = -apple_size


def draw_text(text, font_type, color, x, y):
    image = font_type.render(text, True, color)
    screen.blit(image, (x, y))


# Main game loop
running = True

while running:

    clock.tick(FPS)

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_over and event.key == pygame.K_r:
                score = 0
                lives = 3
                apple_speed = 4
                reset_apple()
                game_over = False

    if not game_over:

        # Player movement
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            basket.x -= basket_speed

        if keys[pygame.K_RIGHT]:
            basket.x += basket_speed

        # Keep basket inside the screen
        basket.x = max(
            0,
            min(WIDTH - basket_width, basket.x)
        )

        # Move apple
        apple.y += apple_speed

        # Collision detection
        if basket.colliderect(apple):

            score += 1

            # Increase difficulty gradually
            apple_speed = min(12, 4 + score // 5)

            reset_apple()

        # Apple missed
        if apple.y > HEIGHT:

            lives -= 1
            reset_apple()

            if lives <= 0:
                game_over = True

    # Drawing
    screen.fill(SKY)

    # Ground
    pygame.draw.rect(
        screen,
        GREEN,
        (0, HEIGHT - 30, WIDTH, 30)
    )

    # Basket
    pygame.draw.rect(
        screen,
        BROWN,
        basket,
        border_radius=8
    )

    # Basket rim
    pygame.draw.line(
        screen,
        (90, 50, 20),
        (basket.left, basket.top),
        (basket.right, basket.top),
        5
    )

    # Apple
    pygame.draw.circle(
        screen,
        RED,
        apple.center,
        apple_size // 2
    )

    # Apple stem
    pygame.draw.line(
        screen,
        BROWN,
        (apple.centerx, apple.top),
        (apple.centerx + 3, apple.top - 7),
        3
    )

    # Score and lives
    draw_text(f"Score: {score}", font, BLACK, 20, 20)
    draw_text(f"Lives: {lives}", font, BLACK, 650, 20)

    # Game over
    if game_over:

        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)

        screen.blit(overlay, (0, 0))

        title = big_font.render(
            "GAME OVER",
            True,
            WHITE
        )

        screen.blit(
            title,
            title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
        )

        message = font.render(
            f"Final Score: {score} | Press R to Restart",
            True,
            WHITE
        )

        screen.blit(
            message,
            message.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30))
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
