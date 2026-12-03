# Python Game

A learning project built with Python and Pygame. Move and jump through a
scrolling night forest while avoiding ghosts, with character animations and
background music. The game window is 618 x 359 pixels.

## Features

- Move the player left and right and jump over ghosts.
- Four animation frames for each movement direction.
- A continuously scrolling background.
- Ghost enemies that move across the screen and end the game on collision.
- A Game Over screen with a **Play again** button.
- Looping background music at 30% volume. Music stops on Game Over and starts
  from the beginning when you restart.
- A frame rate capped at 15 FPS.

## Requirements

- Python 3.13.5 or newer. The development version is pinned to `3.13.5` in
  `.python-version`; `pyproject.toml` requires `>=3.13.5`.
- The `uv` dependency manager.
- Pygame `>=2.6.1`, installed with the project dependencies.

## Run the game

Run these commands from the project root:

```sh
uv sync --locked
uv run python main.py
```

`uv sync --locked` creates a local `.venv` environment and installs the
dependencies from `uv.lock`.

Start the game from the project root because the paths to images, fonts, and
sounds are relative. After changing the code, save the file and restart the game.

## Controls

| Action | Control |
| --- | --- |
| Move left | Left arrow |
| Move right | Right arrow |
| Jump | Space |
| Restart after Game Over | Click **Play again** |
| Quit | Close the game window |

Colliding with a ghost ends the round and stops the music. Clicking **Play again**
clears the ghosts, resets the player's position and jump state, and restarts
the music.

## Settings

The main settings are defined in `main.py`:

- `player_speed = 5`: movement speed in pixels per frame.
- `clock.tick(15)`: maximum frame rate.
- `pygame.time.set_timer(ghost_timer, 2500)`: spawn a ghost every 2.5 seconds.
- `bg_sounds.set_volume(0.3)`: music volume, from `0.0` to `1.0`.

Movement and animation depend on the frame rate, so changing the FPS limit also
changes the speed of the game.

## Project structure

```text
python-game/
├── main.py                  # Game loop, controls, animation, and audio
├── images/
│   ├── bg.png               # Scrolling background
│   ├── ghost.png            # Ghost enemy
│   ├── icon-runner.png      # Window icon
│   ├── player-left-1.png    # Left-facing animation frames: 1-4
│   ├── player-right-1.png   # Right-facing animation frames: 1-4
│   └── soccer.png           # Additional image, currently unused
├── sounds/
│   └── bg-sound.ogg         # Background music
├── fonts/
│   └── TikTokSans-VariableFont.ttf  # Game Over and restart labels
├── .python-version          # Development Python version
├── pyproject.toml           # Project metadata and dependencies
├── uv.lock                  # Locked dependency versions
└── README.md
```
