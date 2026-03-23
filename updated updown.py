import pygame
import sys
from physics import gravity_force, magnetic_force
from graph import plot_graph   # import graph function

# Initialize pygame
pygame.init()

# Screen setup
width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Anti-Gravity Simulation")

# Font
font = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()

# Object position
x = 300
y = 300

# Initial values
mass = 1
k = 5000

running = True

while running:

    screen.fill((0, 0, 0))  # black background

    # Distance from center
    distance = abs(300 - y) + 1

    # Calculate forces
    g_force = gravity_force(mass)
    m_force = magnetic_force(k, distance)

    # Movement logic
    if m_force > g_force:
        y -= 1
    else:
        y += 1

    # Draw floating ball
    pygame.draw.circle(screen, (0, 255, 255), (x, int(y)), 20)

    # Display text
    text1 = font.render(f"Magnet Strength (k): {k}", True, (255, 255, 255))
    text2 = font.render(f"Mass (m): {mass}", True, (255, 255, 255))
    text3 = font.render("Press G for Graph", True, (255, 255, 0))

    screen.blit(text1, (20, 20))
    screen.blit(text2, (20, 50))
    screen.blit(text3, (20, 80))

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Increase magnet strength
            if event.key == pygame.K_UP:
                k += 500

            # Decrease magnet strength
            if event.key == pygame.K_DOWN:
                k = max(0, k - 500)

            # Increase mass
            if event.key == pygame.K_RIGHT:
                mass += 0.5

            # Decrease mass
            if event.key == pygame.K_LEFT:
                mass = max(0.5, mass - 0.5)

            # Show graph
            if event.key == pygame.K_g:
                plot_graph(k)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
