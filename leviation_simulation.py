import pygame
import sys

# Initialize pygame
pygame.init()

# Screen size
width = 600
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Anti-Gravity Levitation Simulation")

# Object position
x = 300
y = 300

# Movement direction
direction = 1

clock = pygame.time.Clock()

running = True

while running:

    screen.fill((0, 0, 0))  # black background

    # Draw levitating object
    pygame.draw.circle(screen, (0, 255, 255), (x, y), 20)

    # Floating motion
    y += direction * 1

    if y > 350:
        direction = -1
    if y < 250:
        direction = 1

    # Exit condition
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
