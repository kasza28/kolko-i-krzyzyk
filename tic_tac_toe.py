import pygame
import sys
import random
import numpy as np

pygame.init()
pygame.mixer.init()

# ---------------- DŹWIĘK ----------------
def win_sound():
    sample_rate = 44100
    duration = 0.25
    melody = [523, 659, 784, 1047]

    for freq in melody:
        t = np.linspace(0, duration, int(sample_rate * duration))
        wave = (np.sin(2 * np.pi * freq * t) * 12000).astype(np.int16)
        stereo = np.column_stack((wave, wave))

        sound = pygame.sndarray.make_sound(stereo)
        sound.set_volume(0.3)
        sound.play()
        pygame.time.delay(int(duration * 1000))

# ---------------- OKNO ----------------
WIDTH, HEIGHT = 450, 450
SQUARE_SIZE = WIDTH // 3

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kółko i Krzyżyk")

# ---------------- KOLORY ----------------
BG = (20, 20, 20)
LINE = (200, 200, 200)
X_COLOR = (220, 50, 50)
O_COLOR = (50, 220, 120)
WIN_COLOR = (255, 215, 0)

# ---------------- FONTY ----------------
font = pygame.font.SysFont(None, 120)
big_font = pygame.font.SysFont(None, 60)
small_font = pygame.font.SysFont(None, 30)

# ---------------- PRZYCISKI MENU ----------------
ai_button = pygame.Rect(WIDTH//2 - 120, 190, 240, 50)
pvp_button = pygame.Rect(WIDTH//2 - 120, 260, 240, 50)

# ---------------- STAN GRY ----------------
board = [[None for _ in range(3)] for _ in range(3)]
current_player = "X"
winner = None
winning_line = []
game_over = False
result_text = ""

game_mode = None
in_menu = True

confetti = []

# ---------------- KONFETTI ----------------
def spawn_confetti():
    for _ in range(80):
        confetti.append([
            random.randint(0, WIDTH),
            random.randint(0, HEIGHT),
            random.randint(-2, 2),
            random.randint(2, 6)
        ])

def draw_confetti():
    for p in confetti:
        pygame.draw.circle(
            screen,
            (random.randint(150,255), random.randint(150,255), random.randint(150,255)),
            (p[0], p[1]),
            4
        )
        p[0] += p[2]
        p[1] += p[3]

# ---------------- RYSOWANIE ----------------
def draw_lines():
    screen.fill(BG)
    for i in range(1, 3):
        pygame.draw.line(screen, LINE, (0, i*SQUARE_SIZE), (WIDTH, i*SQUARE_SIZE), 5)
        pygame.draw.line(screen, LINE, (i*SQUARE_SIZE, 0), (i*SQUARE_SIZE, HEIGHT), 5)

def draw_figures():
    for r in range(3):
        for c in range(3):
            if board[r][c]:
                text = font.render(board[r][c], True,
                    X_COLOR if board[r][c] == "X" else O_COLOR)

                rect = text.get_rect(center=(
                    c*SQUARE_SIZE + SQUARE_SIZE//2,
                    r*SQUARE_SIZE + SQUARE_SIZE//2
                ))
                screen.blit(text, rect)

def draw_winning_line():
    for r,c in winning_line:
        x = c*SQUARE_SIZE + SQUARE_SIZE//2
        y = r*SQUARE_SIZE + SQUARE_SIZE//2
        pygame.draw.circle(screen, WIN_COLOR, (x,y), 25)

def draw_end_screen():
    if not game_over:
        return

    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(200)
    overlay.fill((0,0,0))
    screen.blit(overlay,(0,0))

    text = big_font.render(result_text, True, (255,255,255))
    screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 40))

    rtxt = small_font.render("R = menu", True, (200,200,200))
    screen.blit(rtxt, (WIDTH//2 - rtxt.get_width()//2, HEIGHT//2 + 20))

def draw_menu():
    screen.fill((20,20,20))

    title = big_font.render("KÓŁKO I KRZYŻYK", True, (255,255,255))
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 80))

    pygame.draw.rect(screen, (60,60,60), ai_button)
    t1 = small_font.render("TY VS KOMPUTER", True, (255,255,255))
    screen.blit(t1, (ai_button.centerx - t1.get_width()//2,
                      ai_button.centery - t1.get_height()//2))

    pygame.draw.rect(screen, (60,60,60), pvp_button)
    t2 = small_font.render("2 GRACZY", True, (255,255,255))
    screen.blit(t2, (pvp_button.centerx - t2.get_width()//2,
                      pvp_button.centery - t2.get_height()//2))

# ---------------- LOGIKA ----------------
def check_winner():
    global winner, winning_line, game_over, result_text

    lines = [
        [(0,0),(0,1),(0,2)],
        [(1,0),(1,1),(1,2)],
        [(2,0),(2,1),(2,2)],
        [(0,0),(1,0),(2,0)],
        [(0,1),(1,1),(2,1)],
        [(0,2),(1,2),(2,2)],
        [(0,0),(1,1),(2,2)],
        [(0,2),(1,1),(2,0)]
    ]

    for line in lines:
        a,b,c = line
        if board[a[0]][a[1]] and board[a[0]][a[1]] == board[b[0]][b[1]] == board[c[0]][c[1]]:
            winner = board[a[0]][a[1]]
            winning_line = line
            game_over = True
            result_text = f"{winner} WYGRAŁ!"

            win_sound()
            spawn_confetti()
            return True

    if all(all(x is not None for x in row) for row in board):
        game_over = True
        result_text = "REMIS!"
        return True

    return False

def ai_move():
    free = [(r,c) for r in range(3) for c in range(3) if board[r][c] is None]
    if free:
        r,c = random.choice(free)
        board[r][c] = "O"

def reset_game():
    global board, current_player, winner, winning_line, game_over, result_text, confetti

    board = [[None for _ in range(3)] for _ in range(3)]
    current_player = "X"
    winner = None
    winning_line = []
    game_over = False
    result_text = ""
    confetti = []

# ---------------- MAIN ----------------
def main():
    global current_player, in_menu, game_mode

    while True:

        # -------- MENU --------
        if in_menu:
            draw_menu()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = pygame.mouse.get_pos()

                    if ai_button.collidepoint((mx,my)):
                        game_mode = "AI"
                        in_menu = False
                        reset_game()

                    if pvp_button.collidepoint((mx,my)):
                        game_mode = "PVP"
                        in_menu = False
                        reset_game()

            pygame.display.update()
            continue

        # -------- GRA --------
        draw_lines()
        draw_figures()
        draw_winning_line()
        draw_confetti()
        draw_end_screen()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    in_menu = True
                    reset_game()

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                x,y = pygame.mouse.get_pos()
                r = y // SQUARE_SIZE
                c = x // SQUARE_SIZE

                if board[r][c] is None:
                    board[r][c] = current_player

                    if check_winner():
                        continue

                    current_player = "O" if current_player == "X" else "X"

                    if game_mode == "AI" and current_player == "O":
                        pygame.time.delay(200)
                        ai_move()

                        if check_winner():
                            continue

                        current_player = "X"

        pygame.display.update()

if __name__ == "__main__":
    main()