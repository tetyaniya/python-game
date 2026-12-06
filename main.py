import pygame

# Initial game setup
clock = pygame.time.Clock()

pygame.init()

screen = pygame.display.set_mode((618, 359)) # flags=pygame.NOFRAME
pygame.display.set_caption("Pygame My Game")
icon = pygame.image.load("images/icon-runner.png")
pygame.display.set_icon(icon)

# Main variables
label = pygame.font.Font('fonts/TikTokSans-VariableFont.ttf', 40)
game_over_label = label.render('Game Over!', True, (193, 196, 199))
restart_label = label.render('Play again', True, (115, 132, 148))
restart_label_rect = restart_label.get_rect(topleft=(180, 150))

bg_sounds = pygame.mixer.Sound("sounds/bg-sound.ogg")
bg_sounds.set_volume(0.3)  # Set the volume to 30%
bg_sounds.play(-1)  # Loop the background sound

bg = pygame.image.load("images/bg.png").convert_alpha()
bg_x = 0

ghost = pygame.image.load("images/ghost.png").convert_alpha()
ghost_timer = pygame.USEREVENT + 1
pygame.time.set_timer(ghost_timer, 2500)  # Spawn a ghost every 2.5 seconds
ghost_list_in_game = []

bullet = pygame.image.load("images/bullet.png").convert_alpha()
bullets = []
bullets_left = 15

walk_left = [
  pygame.image.load("images/player-left-1.png").convert_alpha(),
  pygame.image.load("images/player-left-2.png").convert_alpha(),
  pygame.image.load("images/player-left-3.png").convert_alpha(),
  pygame.image.load("images/player-left-4.png").convert_alpha(),
]

walk_right = [
  pygame.image.load("images/player-right-1.png").convert_alpha(),
  pygame.image.load("images/player-right-2.png").convert_alpha(),
  pygame.image.load("images/player-right-3.png").convert_alpha(),
  pygame.image.load("images/player-right-4.png").convert_alpha(),
]

player_anim_count = 0
bg_x = 0

player_speed = 5
player_x = 150
player_y = 250

is_jumping = False
jump_count = 8

gamePlay = True

# Main game loop
running = True
while running:
  screen.blit(bg, (bg_x, 0))
  screen.blit(bg, (bg_x + 618, 0))

  if gamePlay:
    player_rect = walk_left[0].get_rect(topleft=(player_x, player_y))

    if ghost_list_in_game:
      # додає лічильник до ітерованого об’єкта та повертає його як кортеж (індекс, елемент)
      for i, el in enumerate(ghost_list_in_game):
        el.x -= 8
        screen.blit(ghost, el)

        if el.x < -50:
          ghost_list_in_game.pop(i)

        # чи не зіштовхнулись player з ghost
        if player_rect.colliderect(el):
          gamePlay = False
          bg_sounds.stop()
          print("Game Over!", flush=True)
          #running = False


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
      if jump_count >= -8:
        if jump_count > 0:
          player_y -= (jump_count ** 2) / 2
        else:
          player_y += (jump_count ** 2) / 2
        jump_count -= 1
      else:
        jump_count = 8
        is_jumping = False

    if player_anim_count == 3:
        player_anim_count = 0
    else:
      player_anim_count += 1

    bg_x -= 2
    if bg_x == -618:
      bg_x = 0

    if bullets:
      for (i, el) in enumerate(bullets):
        screen.blit(bullet, (el.x, el.y))
        el.x += 4

        if el.x > 620:
          bullets.pop(i)

        if ghost_list_in_game:
          for (j, ghost_el) in enumerate(ghost_list_in_game):
            # чи не зіштовхнулись bullet з ghost
            if el.colliderect(ghost_el):
              bullets.pop(i)
              ghost_list_in_game.pop(j)
              break
  else:
    screen.fill((87, 88, 89))
    screen.blit(game_over_label, (180, 100))
    screen.blit(restart_label, restart_label_rect)

    mouse = pygame.mouse.get_pos()
    if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
      gamePlay = True
      bg_sounds.play(-1)
      ghost_list_in_game.clear()
      player_x = 150
      player_y = 250
      is_jumping = False
      jump_count = 8
      bullets.clear()

  pygame.display.update()

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == ghost_timer:
      ghost_list_in_game.append(ghost.get_rect(topleft=(620, 250)))
    if gamePlay and event.type == pygame.KEYUP and event.key == pygame.K_b and bullets_left > 0:
      bullet_rect = bullet.get_rect(topleft=(player_x + 30, player_y + 10))
      bullets.append(bullet_rect)
      bullets_left -= 1

  clock.tick(15)

pygame.quit()
