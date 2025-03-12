import pygame
import random

pygame.init()
screen = pygame.display.set_mode((900, 504))
pygame.display.set_caption("Flappy Bird")

bird = pygame.image.load("flappyBird.png")
bird = pygame.transform.scale(bird, (150, 100))

pipe = pygame.image.load("flappybirdPipe.png")
pipe = pygame.transform.scale(pipe, (250, 400))
pipe_reverse = pygame.transform.flip(pipe, False, True)

bg = pygame.image.load("fbBackground.png")
bg_width = bg.get_width()

bird_x = screen.get_width() / 6
bird_y = 275
velocity = 0
gravity = 500
jump_speed = -250

bg1 = 0
bg2 = bg_width

gap = 350
pipe_pairs = [[600, random.randint(-150, 0)]]

scroll_speed = 2.5
pipe_speed = 250
pipe_interval = 1350
last_pipe_time = pygame.time.get_ticks()

game_over = False
font = pygame.font.SysFont("Arial", 64)

clock = pygame.time.Clock()

while not game_over:
    dt = clock.tick(60) / 1000  # Delta zaman hesabı

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                velocity = jump_speed

    velocity += gravity * dt
    bird_y += velocity * dt

    if pygame.time.get_ticks() - last_pipe_time > pipe_interval:
        pipe_pairs.append([900, random.randint(-250, 0)])
        last_pipe_time = pygame.time.get_ticks()

    pipe_pairs = [pair for pair in pipe_pairs if pair[0] > -250]

    screen.fill((255, 255, 255))
    screen.blit(bg, (bg1, 0))
    screen.blit(bg, (bg2, 0))

    for pair in pipe_pairs:
        screen.blit(pipe, pair)
        screen.blit(pipe_reverse, (pair[0], pair[1] + 360))
        pair[0] -= pipe_speed * dt

    screen.blit(bird, (bird_x, bird_y))

    if bird_y < -100 or bird_y > 504:
        game_over = True

    # Arka plan kaydırma
    bg1 -= scroll_speed
    bg2 -= scroll_speed
    if bg1 <= -bg_width:
        bg1 = bg_width
    if bg2 <= -bg_width:
        bg2 = bg_width

    if game_over:
        game_over_text = font.render("Oyun Bitti", True, (255, 0, 0))
        screen.blit(game_over_text, (screen.get_width() // 2 - game_over_text.get_width() // 2, 175))

    pygame.display.flip()
