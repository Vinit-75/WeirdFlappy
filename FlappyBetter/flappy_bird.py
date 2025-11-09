import pygame
import sys

pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Load images
# Load images
bg = pygame.image.load("background.png").convert()
bg = pygame.transform.scale(bg, (800, 200))   # resize to screen size

ground = pygame.image.load("ground.png").convert_alpha()
ground = pygame.transform.scale(ground, (800, 200))   # adjust height as needed

bird_img = pygame.image.load("bird.png").convert_alpha()
bird_img = pygame.transform.scale(bird_img, (50, 50))   # resize bird
# Bird variables
bird_x = 50
bird_y = 300
bird_vel = 0
gravity = 0.4
jump_strength = -7

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_vel = jump_strength  # Jump when SPACE is pressed

    # Bird physics
    bird_vel += gravity
    bird_y += bird_vel

    # If bird touches ground → reset
    if bird_y > HEIGHT - 100:
        bird_y = 300
        bird_vel = 0

    # DRAW (Important: draw background first to clear screen)
    screen.blit(bg, (0, 0))
    screen.blit(ground, (0, 200))                # Clears old frame
    screen.blit(bird_img, (bird_x, bird_y))
    

    pygame.display.update()
    clock.tick(60)
