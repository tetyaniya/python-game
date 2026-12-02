import pygame

# Початкові налаштування гри
clock = pygame.time.Clock()

pygame.init()

screen = pygame.display.set_mode((618, 359)) # flags=pygame.NOFRAME
pygame.display.set_caption("Pygame My Game")
icon = pygame.image.load("images/icon-runner.png")
pygame.display.set_icon(icon)

# Основні змінні
# myfont = pygame.font.Font('fonts/TikTokSans-VariableFont.ttf', 40)
# text_logo = myfont.render('My Game', True, 'White')

bg_sounds = pygame.mixer.Sound("sounds/bg-sound.ogg")
bg_sounds.set_volume(0.3)  # Set the volume to 30%
bg_sounds.play(-1)  # Loop the background sound

bg = pygame.image.load("images/bg.png")

walk_left = [
  pygame.image.load("images/player-left-1.png"),
  pygame.image.load("images/player-left-2.png"),
  pygame.image.load("images/player-left-3.png"),
  pygame.image.load("images/player-left-4.png"),
]

walk_right = [
  pygame.image.load("images/player-right-1.png"),
  pygame.image.load("images/player-right-2.png"),
  pygame.image.load("images/player-right-3.png"),
  pygame.image.load("images/player-right-4.png"),
]

player_anim_count = 0
bg_x = 0

player_speed = 5
player_x = 150
player_y = 250

is_jumping = False
jump_count = 7

# Цикл для створення гри
running = True
while running:
  screen.blit(bg, (bg_x, 0))
  screen.blit(bg, (bg_x + 618, 0))


  keys = pygame.key.get_pressed()
  if keys[pygame.K_LEFT]:
    screen.blit(walk_left[player_anim_count], (player_x, player_y))
  else:
    screen.blit(walk_right[player_anim_count], (player_x, player_y))

  if keys[pygame.K_LEFT] and player_x > 0:
    player_x -= player_speed
  elif keys[pygame.K_RIGHT] and player_x < 550:
    player_x += player_speed

  if not is_jumping:
    if keys[pygame.K_SPACE]:
      is_jumping = True
  else:
    if jump_count >= -7:
      if jump_count > 0:
        player_y -= (jump_count ** 2) / 2
      else:
        player_y += (jump_count ** 2) / 2
      jump_count -= 1
    else:
      jump_count = 7
      is_jumping = False

  if player_anim_count == 3:
      player_anim_count = 0
  else:
    player_anim_count += 1

  bg_x -= 2
  if bg_x == -618:
    bg_x = 0


  pygame.display.update()

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

  clock.tick(15)

pygame.quit()