# Pioneer Clicker, Step 2: Put Pete on the Screen
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 1.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
GAME_SIZE = (600, 700)
fullscreen = False
screen = pygame.display.set_mode(GAME_SIZE, pygame.RESIZABLE | pygame.SCALED)
canvas = pygame.Surface(GAME_SIZE)
pygame.display.set_caption("Pokemon Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48   # NEW
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load Pete's picture. The file is 535 x 466 pixels, too big for the window,
# so we shrink it to 300 x 261 (same shape, just smaller).
click_img = pygame.image.load("Zekrom2.png")                       # NEW
click_img = pygame.transform.scale(click_img, (300, 300))  
logo_img = pygame.image.load("Pokemon Black and White2.png")  # NEW
background_img = pygame.image.load("Lighting.jpg")  # NEW

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(160, 60))    # NEW: Pete sits near the top
logo_rect = logo_img.get_rect(topleft=(160, 550))     # NEW: logo sits below the text

# === GAME VARIABLES ===
score = 0     # How many points the player has earned               # NEW
ppc = 1       # Points Per Click, how much each click is worth      # NEW
cost = 100    # How much the next upgrade costs                     # NEW
# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
                          # Player clicked the X to close the window
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_F11, pygame.K_ESCAPE):
                fullscreen = not fullscreen
                if fullscreen:
                    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN | pygame.SCALED)
                else:
                    screen = pygame.display.set_mode(GAME_SIZE, pygame.RESIZABLE | pygame.SCALED)
        if event.type == pygame.MOUSEBUTTONDOWN:                    # NEW
            mouse_pos = (event.pos[0] * GAME_SIZE[0] // screen.get_width(),
                         event.pos[1] * GAME_SIZE[1] // screen.get_height())
            # Did the player click on Pete?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(mouse_pos):                  # NEW
                score = score + ppc          # NEW: reward the player with ppc points

               # Did the player click on the logo AND have enough score to afford it?
            if logo_rect.collidepoint(mouse_pos) and score >= cost:   # NEW
                score = score - cost         # NEW: pay the cost
                ppc = ppc + 1                # NEW: each click is now worth one more point
                cost = int(cost * 1.5)          # NEW: the next upgrade costs 50% more

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    canvas.fill((0,0,0))             # Black. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    canvas.blit(background_img, (0, 0))  # NEW
    canvas.blit(click_img, click_rect)                   # NEW

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    canvas.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (50, 360))   # CHANGED
    canvas.blit(font.render(f"PPC: {ppc}", True, (255, 255, 255)), (50, 410))       # NEW
    canvas.blit(font.render(f"Upgrade: {cost}", True, (255, 255, 255)), (50, 460))   # NEW
    if score >= cost:  # NEW
        canvas.blit(logo_img, logo_rect)
    # The Store logo is the upgrade button.


    # Tell PyGame to actually show everything we just drew this frame.
    scaled_canvas = pygame.transform.scale(canvas, screen.get_size())
    screen.blit(scaled_canvas, (0, 0))
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()
