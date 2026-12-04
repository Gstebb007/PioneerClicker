# Pioneer Clicker, Step 5: Prices That Grow (the Finished Game)
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 4.

import os
import random
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pioneer Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
bonus_font = pygame.font.Font(None, 30)
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load Pete's picture and the Store logo (the upgrade button).
# Pete's file is 535 x 466 pixels, too big for the window, so we shrink it.
click_img = pygame.image.load("pete.png")
logo_img = pygame.image.load("Store.png")
click_sound = pygame.mixer.Sound("dragon-studio-pop-402324.mp3")
pickaxe_img = pygame.transform.scale(pygame.image.load("pickaxe.png"), (48, 48))
pickaxe_sound = pygame.mixer.Sound("creatorshome-pickaxe-blow-333695.mp3")
click_img = pygame.transform.scale(click_img, (300, 261))

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(150, 30))    # Pete sits near the top
logo_rect = logo_img.get_rect(topleft=(180, 540))     # Logo sits below the text
pickaxe_rect = pickaxe_img.get_rect()

# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 1       # Points Per Click, how much each click is worth
cost = 100    # How much the next upgrade costs
pickaxe_visible = False
next_pickaxe_spawn = pygame.time.get_ticks() + 30000
bonus_until = 0

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:
    current_time = pygame.time.get_ticks()
    if current_time >= next_pickaxe_spawn:
        pickaxe_visible = True
        pickaxe_rect.topleft = (
            random.randint(0, screen.get_width() - pickaxe_rect.width),
            random.randint(0, screen.get_height() - pickaxe_rect.height),
        )
        next_pickaxe_spawn = current_time + 30000

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Collect the pickaxe for a temporary 5x points bonus.
            pickaxe_hit = pickaxe_visible and pickaxe_rect.collidepoint(event.pos)
            if pickaxe_hit:
                pickaxe_visible = False
                bonus_until = current_time + 15000
                pickaxe_sound.play()

            # Did the player click on Pete?
            # collidepoint checks if the mouse position is inside the rect.
            elif click_rect.collidepoint(event.pos):
                multiplier = 5 if current_time < bonus_until else 1
                score = score + ppc * multiplier
                click_sound.play()

            # Did the player click on the logo AND have enough score to afford it?
            if not pickaxe_hit and logo_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost         # Pay the cost
                ppc = ppc + 1                # Each click is now worth one more point
                cost = int(cost * 1.5)       # NEW: next upgrade costs 50 percent more
    # --- Draw everything to the screen ---
    
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((0, 255, 255))             # White. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    screen.blit(click_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 410))
    screen.blit(font.render(f"Upgrade: {cost}", True, (0, 0, 0)), (200, 460))

    if current_time < bonus_until:
        seconds_left = (bonus_until - current_time + 999) // 1000
        screen.blit(
            bonus_font.render(f"5x bonus: {seconds_left}s", True, (0, 0, 0)),
            (200, 510),
        )

    # Only show the logo (the upgrade button) when the player can afford it.
    if score >= cost:                                               # NEW
        screen.blit(logo_img, logo_rect)                            # CHANGED: indented

    if pickaxe_visible:
        screen.blit(pickaxe_img, pickaxe_rect)

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 5 -----SS