import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600)) # flags=pygame.NOFRAME
pygame.display.set_caption("Pygame My Game")

running = True

while running:
  pygame.display.update()

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
      pygame.quit()