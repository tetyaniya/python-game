import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600)) # flags=pygame.NOFRAME
pygame.display.set_caption("Pygame My Game")
icon = pygame.image.load("images/icon-runner.png")
pygame.display.set_icon(icon)

running = True

while running:
  pygame.display.update()

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
      pygame.quit()
    elif event.type == pygame.KEYDOWN:
      if event.key == pygame.K_a:
        screen.fill((29, 36, 105))