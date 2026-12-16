
import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
FPS = 10

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Colors
BLACK = (20, 20, 20)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 120, 0)
RED = (255, 50, 50)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 40, bold=True)


def create_food(snake):
    """Generate food on a free cell."""
    free_cells = [
        (x, y)
        for x in range(0, WIDTH, CELL_SIZE)
        for y in range(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake
    ]

    if not free_cells:
        return None

    return random.choice(free_cells)


def reset_game():
    snake = [(300, 200), (280, 200), (260, 200)]
    direction = (CELL_SIZE, 0)
    food = create_food(snake)
    score = 0
    game_over = False

    return snake, direction, food, score, game_over


def draw_game(snake, food, score):
    screen.fill(BLACK)

    # Draw food
    if food is not None:
        pygame.draw.rect(
            screen, RED,
            (food[0], food[1], CELL_SIZE, CELL_SIZE)
        )

    # Draw snake
    for index, segment in enumerate(snake):
        color = GREEN if index == 0 else DARK_GREEN

        pygame.draw.rect(
            screen,
            color,
            (segment[0], segment[1], CELL_SIZE, CELL_SIZE)
        )

    # Draw score
    score_text = font.render(
        f"Score: {score}", True, WHITE
    )
    screen.blit(score_text, (10, 10))

    pygame.display.update()


def show_game_over(score):
    screen.fill(BLACK)

    title = big_font.render("GAME OVER", True, RED)
    score_text = font.render(
        f"Final Score: {score}", True, WHITE
    )
    restart_text = font.render(
        "Press R to Restart", True, GREEN
    )
    quit_text = font.render(
        "Press ESC to Quit", True, GRAY
    )

    screen.blit(
        title,
        (WIDTH // 2 - title.get_width() // 2, 100)
    )

    screen.blit(
        score_text,
        (WIDTH // 2 - score_text.get_width() // 2, 170)
    )

    screen.blit(
        restart_text,
        (WIDTH // 2 - restart_text.get_width() // 2, 230)
    )

    screen.blit(
        quit_text,
        (WIDTH // 2 - quit_text.get_width() // 2, 270)
    )

    pygame.display.update()


# Start game
snake, direction, food, score, game_over = reset_game()

# Game loop
while True:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

            if game_over and event.key == pygame.K_r:
                snake, direction, food, score, game_over = reset_game()

            elif not game_over:

                if event.key == pygame.K_UP:
                    new_direction = (0, -CELL_SIZE)

                elif event.key == pygame.K_DOWN:
                    new_direction = (0, CELL_SIZE)

                elif event.key == pygame.K_LEFT:
                    new_direction = (-CELL_SIZE, 0)

                elif event.key == pygame.K_RIGHT:
                    new_direction = (CELL_SIZE, 0)

                else:
                    new_direction = direction

                # Prevent reversing direction
                if (
                    new_direction[0] != -direction[0]
                    or new_direction[1] != -direction[1]
                ):
                    direction = new_direction

    if not game_over:

        # Calculate next position
        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]

        new_head = (head_x, head_y)

        # Check wall collision
        if (
            head_x < 0 or head_x >= WIDTH
            or head_y < 0 or head_y >= HEIGHT
        ):
            game_over = True

        else:
            # Check whether food is eaten
            eating = new_head == food

            # Check self collision
            body_to_check = snake if eating else snake[:-1]

            if new_head in body_to_check:
                game_over = True

            else:
                snake.insert(0, new_head)

                if eating:
                    score += 1
                    food = create_food(snake)
                else:
                    snake.pop()

                # All cells occupied
                if food is None:
                    game_over = True

        if not game_over:
            draw_game(snake, food, score)

    else:
        show_game_over(score)

    clock.tick(FPS)
