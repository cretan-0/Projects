import pygame
import sys
import random

# Inițializare pygame
pygame.init()

# Setări fereastră (simulăm un telefon de 6.3 inch cu raport de 9:19)
screen_width = 360
screen_height = 760
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Minge care se lovește de ziduri")

# Culoare
white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)

# Definirea mingii
ball_radius = 20
ball_x = screen_width // 2
ball_y = screen_height // 2
ball_dx = 8  # Viteza mai mare pe axa X
ball_dy = 8  # Viteza mai mare pe axa Y

# Culoarea inițială a mingii
ball_color = red

# Coliziune
collision_points = []

# Funcție pentru a genera o culoare aleatorie
def random_color():
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

# Ciclu principal de joc
clock = pygame.time.Clock()

while True:
    # Evenimente (pentru a închide fereastra)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Mișcarea mingii
    ball_x += ball_dx
    ball_y += ball_dy

    # Verificăm coliziunile și adăugăm punctele de coliziune
    if ball_x - ball_radius <= 0:  # Coliziune cu zidul stâng
        ball_dx = -ball_dx
        collision_points.append((0, ball_y))  # Punctul de coliziune cu zidul stâng
        ball_radius += 0.1  # Creștem dimensiunea mingii puțin (0.1 pixeli)
        ball_color = random_color()  # Schimbăm culoarea mingii
    elif ball_x + ball_radius >= screen_width:  # Coliziune cu zidul drept
        ball_dx = -ball_dx
        collision_points.append((screen_width, ball_y))  # Punctul de coliziune cu zidul drept
        ball_radius += 0.1  # Creștem dimensiunea mingii puțin (0.1 pixeli)
        ball_color = random_color()  # Schimbăm culoarea mingii

    if ball_y - ball_radius <= 0:  # Coliziune cu zidul de sus
        ball_dy = -ball_dy
        collision_points.append((ball_x, 0))  # Punctul de coliziune cu zidul de sus
        ball_radius += 0.1  # Creștem dimensiunea mingii puțin (0.1 pixeli)
        ball_color = random_color()  # Schimbăm culoarea mingii
    elif ball_y + ball_radius >= screen_height:  # Coliziune cu zidul de jos
        ball_dy = -ball_dy
        collision_points.append((ball_x, screen_height))  # Punctul de coliziune cu zidul de jos
        ball_radius += 0.1  # Creștem dimensiunea mingii puțin (0.1 pixeli)
        ball_color = random_color()  # Schimbăm culoarea mingii

    # Umple fundalul cu negru
    screen.fill(black)

    # Desenează chenarul dreptunghiular
    pygame.draw.rect(screen, white, pygame.Rect(0, 0, screen_width, screen_height), 5)  # 5 reprezintă grosimea liniei

    # Desenează mingea
    pygame.draw.circle(screen, ball_color, (ball_x, ball_y), int(ball_radius))

    # Desenează liniile de coliziune (fire) către ziduri
    for point in collision_points:
        pygame.draw.line(screen, white, (ball_x, ball_y), point, 1)

    # Actualizează ecranul
    pygame.display.flip()

    # Controlul vitezei jocului
    clock.tick(60)
