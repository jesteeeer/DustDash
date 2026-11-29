import pygame
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Dust Dash")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

# Load assets
background_img = pygame.image.load("C:/Users/JESTER/Downloads/pygame_woutButton.png")
background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))
button_img = pygame.image.load("C:/Users/JESTER/Downloads/PLAY NO TEXT.png")  # Load the button image
button_width, button_height = 250, 100
button_img = pygame.transform.scale(button_img, (button_width, button_height))
settings_img = pygame.image.load("C:/Users/JESTER/Downloads/SETTINGS BUTTON.png")
settings_img = pygame.transform.scale(settings_img, (50, 50))

# Load font
pixel_font_path = "C:/Users/JESTER/Programming3/python_work/pygame_finals/ka1.ttf"  # Replace with the actual path to your font file
try:
    title_font = pygame.font.Font(pixel_font_path, 100)  # Font for the title
    button_font = pygame.font.Font(pixel_font_path, 40)  # Font for the button
except FileNotFoundError:
    print(f"Error: Font file '{pixel_font_path}' not found.")
    pygame.quit()
    sys.exit()

# Button position
button_x = (WIDTH - button_width) // 2 - 250
button_y = HEIGHT // 2
settings_x, settings_y = WIDTH - 60, 10  # Settings icon in the top-right corner

# Settings state
settings_open = False
music_on = True
sound_on = True
notifications_on = True

def draw_title():
    # Draw the "Dust Dash" title
    title_surface = title_font.render("Dune Dash", True, WHITE)
    title_rect = title_surface.get_rect(center=(WIDTH // 2 - 230, HEIGHT // 2 - 120 ))
    screen.blit(title_surface, title_rect)

def draw_button():
    mouse_pos = pygame.mouse.get_pos()
    if button_x <= mouse_pos[0] <= button_x + button_width and button_y <= mouse_pos[1] <= button_y + button_height:
        scaled_button = pygame.transform.scale(button_img, (button_width + 10, button_height + 30))  # Enlarge on hover
        screen.blit(scaled_button, (button_x - 5, button_y - 15))
    else:
        screen.blit(button_img, (button_x, button_y))

    # Draw text on button
    text_surface = button_font.render("PLAY", True, WHITE)
    text_rect = text_surface.get_rect(center=(button_x + button_width // 2, button_y + button_height // 1 - 45))
    screen.blit(text_surface, text_rect)

def draw_settings():
    global settings_open

    # Draw settings icon
    screen.blit(settings_img, (settings_x, settings_y))
   
    if settings_open:
        # Draw settings menu background
        menu_width, menu_height = 400, 300
        menu_x = (WIDTH - menu_width) // 2
        menu_y = (HEIGHT - menu_height) // 2
        pygame.draw.rect(screen, (50, 50, 50), (menu_x, menu_y, menu_width, menu_height), border_radius=10)
       
        # Close button
        close_button_rect = pygame.Rect(menu_x + menu_width - 40, menu_y + 10, 30, 30)
        pygame.draw.rect(screen, (200, 0, 0), close_button_rect, border_radius=5)
        close_font = pygame.font.Font(None, 25)
        close_text = close_font.render("X", True, WHITE)
        screen.blit(close_text, (close_button_rect.x + 10, close_button_rect.y + 5))
       
        # Icons, labels, and toggle switches
        options = [("Music", music_on), ("Sound", sound_on), ("Notifications", notifications_on)]
        icons = [pygame.image.load("C:/Users/JESTER/Downloads/MUSIC_SETTINGS.png"),
                 pygame.image.load("C:/Users/JESTER/Downloads/ON_SETTINGS.png"),
                 pygame.image.load("C:/Users/JESTER/Downloads/ON_SETTINGS.png")]
        icon_size = (30, 30)
       
        for i, (label, state) in enumerate(options):
            y = menu_y + 70 + i * 60
            icon = pygame.transform.scale(icons[i], icon_size)
            screen.blit(icon, (menu_x + 20, y))
           
            # Label
            menu_font = pygame.font.Font(None, 35)
            text_surface = menu_font.render(label, True, WHITE)
            screen.blit(text_surface, (menu_x + 70, y + 5))
           
            # Toggle switch
            toggle_x = menu_x + menu_width - 100
            toggle_y = y
            toggle_width, toggle_height = 60, 30
            toggle_rect = pygame.Rect(toggle_x, toggle_y, toggle_width, toggle_height)
            pygame.draw.rect(screen, (200, 200, 200), toggle_rect, border_radius=15)
           
            if state:  # ON
                pygame.draw.circle(screen, (0, 255, 0), (toggle_x + toggle_width - 15, toggle_y + toggle_height // 2), 15)
            else:  # OFF
                pygame.draw.circle(screen, (255, 0, 0), (toggle_x + 15, toggle_y + toggle_height // 2), 15)


def handle_settings_click(mouse_pos):
    global music_on, sound_on, notifications_on, settings_open


    menu_width, menu_height = 400, 300
    menu_x = (WIDTH - menu_width) // 2
    menu_y = (HEIGHT - menu_height) // 2


    # Close button
    close_button_rect = pygame.Rect(menu_x + menu_width - 40, menu_y + 10, 30, 30)
    if close_button_rect.collidepoint(mouse_pos):
        settings_open = False
        return


    # Toggle switches
    options_rects = [
        pygame.Rect(menu_x + menu_width - 100, menu_y + 70, 60, 30),
        pygame.Rect(menu_x + menu_width - 100, menu_y + 130, 60, 30),
        pygame.Rect(menu_x + menu_width - 100, menu_y + 190, 60, 30),
    ]
    states = [music_on, sound_on, notifications_on]
    for i, rect in enumerate(options_rects):
        if rect.collidepoint(mouse_pos):
            states[i] = not states[i]
    music_on, sound_on, notifications_on = states


def show_menu():
    global settings_open  # Declare settings_open as global

    """Displays the main menu and handles transitions."""
    running = True
    start_button_rect = pygame.Rect(button_x, button_y, button_width, button_height)  # Define the button rect here

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()  # Add pygame.quit to clean up
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                # Check if the start button was clicked
                if start_button_rect.collidepoint(mouse_pos):
                    print("Start Button Clicked")  # Placeholder action for when the button is clicked
                    running = False  # Exit menu and start game
                    break

        # Draw background
        screen.blit(background_img, (0, 0))

        draw_title()        # Draw title
        draw_button()       # Draw button
        draw_settings()     # Draw settings menu
        pygame.display.flip()  # Update the display

