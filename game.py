import random
import sys

import pygame

WIDTH, HEIGHT = 800, 600
FPS = 60

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fast Typing Game")
clock = pygame.time.Clock()

FONT = pygame.font.SysFont("consolas", 32)
SMALL_FONT = pygame.font.SysFont("consolas", 24)

WORD_BANK = [
    "python",
    "pygame",
    "typing",
    "speed",
    "rocket",
    "game",
    "screen",
    "keyboard",
    "window",
    "challenge",
    "focus",
    "code",
    "skill",
    "player",
    "score",
]


def reset_game():
    global active_words, current_text, score, lives, spawn_timer, message, game_over
    active_words = []
    current_text = ""
    score = 0
    lives = 5
    spawn_timer = 0.0
    message = "Type the falling words and press Enter!"
    game_over = False


reset_game()


def spawn_word():
    text = random.choice(WORD_BANK)
    active_words.append(
        {
            "text": text,
            "x": random.randint(40, WIDTH - 220),
            "y": -40,
            "speed": random.randint(90, 180),
            "color": (
                random.randint(100, 255),
                random.randint(100, 255),
                random.randint(100, 255),
            ),
        }
    )


def draw_text(surface, text, x, y, color=(255, 255, 255), size=32):
    font = pygame.font.SysFont("consolas", size)
    rendered = font.render(text, True, color)
    surface.blit(rendered, (x, y))


while True:
    dt = clock.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_r:
                    reset_game()
                continue

            if event.key == pygame.K_BACKSPACE:
                current_text = current_text[:-1]
            elif event.key == pygame.K_RETURN:
                if current_text.strip():
                    matched = None
                    for word in active_words:
                        if word["text"].lower() == current_text.lower():
                            matched = word
                            break

                    if matched:
                        active_words.remove(matched)
                        score += 1
                        message = "Nice!"
                        current_text = ""
                    else:
                        lives -= 1
                        message = "Missed! Try again."
                        current_text = ""
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            elif event.unicode and event.unicode.isalpha() and len(current_text) < 18:
                current_text += event.unicode.lower()

    if not game_over:
        spawn_timer += dt
        if spawn_timer >= 0.8:
            spawn_word()
            spawn_timer = 0.0

        for word in active_words[:]:
            word["y"] += word["speed"] * dt
            if word["y"] > HEIGHT + 20:
                active_words.remove(word)
                lives -= 1
                message = "A word got away!"

        if lives <= 0:
            game_over = True
            message = "Game over! Press R to restart."

    screen.fill((10, 15, 30))

    draw_text(screen, "Fast Typing Game", 20, 20, (255, 215, 0), 42)
    draw_text(screen, f"Score: {score}", 20, 70, (120, 230, 120), 28)
    draw_text(screen, f"Lives: {lives}", 20, 105, (255, 120, 120), 28)
    draw_text(screen, message, 20, 145, (200, 220, 255), 24)
    draw_text(screen, f"Type: {current_text}", 20, HEIGHT - 50, (255, 255, 255), 28)
    draw_text(screen, "Press Enter to submit", 20, HEIGHT - 85, (180, 180, 180), 22)

    for word in active_words:
        draw_text(screen, word["text"], int(word["x"]), int(word["y"]), word["color"], 32)

    if game_over:
        draw_text(screen, "Game over! Press R to restart", 200, HEIGHT // 2, (255, 100, 100), 36)

    pygame.display.flip()
