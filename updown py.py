import pygame
import sys
from physics import gravity_force, magnetic_force
from graph import plot_graph

# Initialize
pygame.init()

# Screen
width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Anti-Gravity Simulation")

# Font
font = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()

# Object position
x = 300
y = 300

# Parameters
mass = 1
k = 5000

running = True

while running:

    screen.fill((0, 0, 0))

    # Distance
    distance = abs(300 - y) + 1

    # Forces
    g_force = gravity_force(mass)
    m_force = magnetic_force(k, distance)

    # Movement
    if m_force > g_force:
        y -= 1
    else:
        y += 1

    # Draw ball
    pygame.draw.circle(screen, (0, 255, 255), (x, int(y)), 20)

    # Display text
    screen.blit(font.render(f"k: {k}", True, (255,255,255)), (20, 20))
    screen.blit(font.render(f"mass: {mass}", True, (255,255,255)), (20, 50))
    screen.blit(font.render("Use Arrow Keys | Press G for Graph", True, (255,255,0)), (20, 80))

    # 🔥 KEY FIX: Use continuous key detection
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        k += 50

    if keys[pygame.K_DOWN]:
        k = max(0, k - 50)

    if keys[pygame.K_RIGHT]:
        mass += 0.1

    if keys[pygame.K_LEFT]:
        mass = max(0.5, mass - 0.1)

    # Event handling (only for quit + G key)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_g:
                plot_graph(k)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
