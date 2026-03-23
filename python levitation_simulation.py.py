import pygame
import sys
from physics import gravity_force, magnetic_force

pygame.init()

width = 600
height = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Anti-Gravity Simulation")

clock = pygame.time.Clock()

x = 300
y = 300

mass = 1
k = 5000

running = True

while running:

    screen.fill((0,0,0))

    distance = abs(300 - y) + 1

    g_force = gravity_force(mass)
    m_force = magnetic_force(k, distance)

    if m_force > g_force:
        y -= 1
    else:
        y += 1

    pygame.draw.circle(screen,(0,255,255),(x,y),20)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
