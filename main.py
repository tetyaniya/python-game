import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600)) # flags=pygame.NOFRAME
pygame.display.set_caption("Pygame My Game")
icon = pygame.image.load("images/icon-runner.png")
pygame.display.set_icon(icon)

myfont = pygame.font.Font('fonts/TikTokSans-VariableFont.ttf', 40)
text_logo = myfont.render('My Game', True, 'White')

player = pygame.image.load("images/soccer.png")

square = pygame.Surface((50, 170))
square.fill(('Blue'))

running = True

while running:
  screen.blit(square, (50, 10))
  screen.blit(text_logo, (150, 100))
  screen.blit(player, (300, 200))

  pygame.draw.circle(screen, 'Red', (70, 40), 30)

  pygame.display.update()

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

pygame.quit()