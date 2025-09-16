import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 500, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong (First to 5 points)")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Paddles
PADDLE_WIDTH, PADDLE_HEIGHT = 10, 70
PLAYER_SPEED = 6
AI_SPEED = 4

left_paddle = pygame.Rect(10, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)  # AI
right_paddle = pygame.Rect(WIDTH-30, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)  # Player

# Ball
ball_size = 15
ball = pygame.Rect(WIDTH//2 - ball_size//2, HEIGHT//2 - ball_size//2, ball_size, ball_size)
ball_speed_x = 5
ball_speed_y = 5

# Score
score_left = 0
score_right = 0
WIN_SCORE = 5
font = pygame.font.SysFont("Arial", 30)

# time
clock = pygame.time.Clock()

# AI difficulty
error_margin = 20

# Game states
START = "start"
PLAYING = "playing"
GAME_OVER = "game_over"
game_state = START
winner = None


def reset_game():
    global score_left, score_right, ball, ball_speed_x, ball_speed_y, error_margin
    score_left = 0
    score_right = 0
    ball.center = (WIDTH // 2, HEIGHT // 2)
    ball_speed_x = 5 * random.choice([-1, 1])
    ball_speed_y = 5 * random.choice([-1, 1])
    error_margin = 20


# Game loop
running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if game_state == START:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    reset_game()
                    game_state = PLAYING

        elif game_state == GAME_OVER:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:  # Restart
                    reset_game()
                    game_state = START

    # START MENU
    if game_state == START:
        title = font.render("PING PONG", True, WHITE)
        msg = font.render("Press SPACE to Start", True, WHITE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//3))
        screen.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//2))
        pygame.display.flip()
        clock.tick(60)
        continue

    # GAME OVER SCREEN
    if game_state == GAME_OVER:
        msg = font.render(f"{winner} Wins!", True, WHITE)
        restart = font.render("Press R to Restart", True, WHITE)
        screen.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//3))
        screen.blit(restart, (WIDTH//2 - restart.get_width()//2, HEIGHT//2))
        pygame.display.flip()
        clock.tick(60)
        continue

    # --- GAMEPLAY ---
    # Player controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= PLAYER_SPEED
    if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
        right_paddle.y += PLAYER_SPEED

    # AI controls
    if left_paddle.centery < ball.centery - error_margin and left_paddle.bottom < HEIGHT:
        left_paddle.y += AI_SPEED
    if left_paddle.centery > ball.centery + error_margin and left_paddle.top > 0:
        left_paddle.y -= AI_SPEED

    # Move ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Ball collision with top/bottom
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # Ball collision with paddles
    if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
        ball_speed_x *= -1

    # Scoring
    if ball.left <= 0:  # AI missed
        score_right += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1
        error_margin = random.randint(10, 40)

    if ball.right >= WIDTH:  # Player missed
        score_left += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1
        error_margin = random.randint(10, 40)

    # Check win
    if score_left >= WIN_SCORE:
        winner = "AI"
        game_state = GAME_OVER
    elif score_right >= WIN_SCORE:
        winner = "Player"
        game_state = GAME_OVER

    # Draw paddles and ball
    pygame.draw.rect(screen, WHITE, left_paddle)
    pygame.draw.rect(screen, WHITE, right_paddle)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    # Draw score
    score_text = font.render(f"{score_left}   {score_right}", True, WHITE)
    screen.blit(score_text, (WIDTH//2 - 30, 20))

    pygame.display.flip()
    clock.tick(60)
