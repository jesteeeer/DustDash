import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Running Game")

# Clock for frame rate
clock = pygame.time.Clock()

# Load background assets
clouds_image = pygame.image.load("C:/Users/JESTER/Programming3/python_work/pygame_finals/desert_clouds.bmp")
mountains_image = pygame.image.load("C:/Users/JESTER/Programming3/python_work/pygame_finals/desert_mountain.bmp")
bg_mountains_image = pygame.image.load("C:/Users/JESTER/Programming3/python_work/pygame_finals/desert_background.bmp")
ground_image = pygame.image.load("C:/Users/JESTER/Programming3/python_work/pygame_finals/GROUND.bmp")

# Scale images
clouds_image = pygame.transform.scale(clouds_image, (WIDTH, HEIGHT // 2))
mountains_image = pygame.transform.scale(mountains_image, (WIDTH, HEIGHT))
bg_mountains_image = pygame.transform.scale(bg_mountains_image, (WIDTH, HEIGHT))
ground_image = pygame.transform.scale(ground_image, (WIDTH, 100))

# Load character sprite
character_image = pygame.image.load("C:/Users/JESTER/Programming3/python_work/pygame_finals/CHARACTER.bmp")
character_image = pygame.transform.scale(character_image, (100, 150))

# Background positions
clouds_x1, clouds_x2 = 0, WIDTH
mountains_x1, mountains_x2 = 0, WIDTH
bg_mountains_x1, bg_mountains_x2 = 0, WIDTH
ground_x1, ground_x2 = 0, WIDTH

# Character variables
character_x, character_y = 100, HEIGHT - 190
character_jump = False
jump_height = 12
jump_velocity = jump_height
is_jumping = False  # Animation toggle for jumping

# Gravity
gravity = 0.8
ground_level = HEIGHT - 120

# Running animation variables
frame_counter = 0
frame_delay = 5  # Controls running speed
run_offset_x = 0  # Horizontal oscillation
run_offset_y = 0  # Vertical bounce

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not character_jump:  # Jump when spacebar is pressed
                character_jump = True
                is_jumping = True

    # Background movement (parallax effect)
    clouds_x1 -= 1
    clouds_x2 -= 1
    mountains_x1 -= 2
    mountains_x2 -= 2
    bg_mountains_x1 -= 3
    bg_mountains_x2 -= 3
    ground_x1 -= 4
    ground_x2 -= 4

    # Reset positions for infinite scrolling
    if clouds_x1 <= -WIDTH:
        clouds_x1 = WIDTH
    if clouds_x2 <= -WIDTH:
        clouds_x2 = WIDTH
    if mountains_x1 <= -WIDTH:
        mountains_x1 = WIDTH
    if mountains_x2 <= -WIDTH:
        mountains_x2 = WIDTH
    if bg_mountains_x1 <= -WIDTH:
        bg_mountains_x1 = WIDTH
    if bg_mountains_x2 <= -WIDTH:
        bg_mountains_x2 = WIDTH
    if ground_x1 <= -WIDTH:
        ground_x1 = WIDTH
    if ground_x2 <= -WIDTH:
        ground_x2 = WIDTH

    # Jump mechanics
    if character_jump:
        character_y -= jump_velocity
        jump_velocity -= gravity
        if character_y >= ground_level:  # Land on the ground
            character_y = ground_level
            character_jump = False
            jump_velocity = jump_height
            is_jumping = False  # Reset jumping state

    # Running animation (bounce and horizontal shift)
    if not character_jump:
        frame_counter += 1
        if frame_counter >= frame_delay:
            frame_counter = 0
            # Alternate between up/down and left/right
            run_offset_x = 4 if run_offset_x == 0 else 0  # Move feet left/right
            run_offset_y = -4 if run_offset_y == 0 else 0  # Bounce up/down

    # Draw backgrounds
    screen.fill((135, 206, 250))  # Sky color
    screen.blit(clouds_image, (clouds_x1, 0))
    screen.blit(clouds_image, (clouds_x2, 0))
    screen.blit(mountains_image, (mountains_x1, 0))
    screen.blit(mountains_image, (mountains_x2, 0))
    screen.blit(bg_mountains_image, (bg_mountains_x1, 0))
    screen.blit(bg_mountains_image, (bg_mountains_x2, 0))
    screen.blit(ground_image, (ground_x1, HEIGHT - 100))
    screen.blit(ground_image, (ground_x2, HEIGHT - 100))

    # Draw character
    if is_jumping:
        # Rotate slightly when jumping
        rotated_character = pygame.transform.rotate(character_image, -15)
        screen.blit(rotated_character, (character_x, character_y))
    else:
        # Apply bounce and oscillation for running
        screen.blit(character_image, (character_x + run_offset_x, character_y + run_offset_y))

    # Update display
    pygame.display.flip()

    # Frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
