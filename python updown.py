import pygame
import sys
from physics import gravity_force, magnetic_force

pygame.init()

width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Anti-Gravity Simulation")

font = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()

x = 300
y = 300

mass = 1
k = 5000

running = True

while running:

    screen.fill((0,0,0))

    # Distance from magnet (center = 300)
    distance = abs(300 - y) + 1

    g_force = gravity_force(mass)
    m_force = magnetic_force(k, distance)

    # Movement based on force
    if m_force > g_force:
        y -= 1
    else:
        y += 1

    # Draw ball
    pygame.draw.circle(screen,(0,255,255),(x,y),20)

    # Display values
    text1 = font.render(f"Magnet Strength (k): {k}", True, (255,255,255))
    text2 = font.render(f"Mass (m): {mass}", True, (255,255,255))

    screen.blit(text1, (20, 20))
    screen.blit(text2, (20, 50))

    # Controls
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                k += 500
            if event.key == pygame.K_DOWN:
                k -= 500
            if event.key == pygame.K_RIGHT:
                mass += 0.5
            if event.key == pygame.K_LEFT:
                mass -= 0.5

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
