import sys
import pygame
import random
import os
from pygame.locals import *
from config import *  # Import constants directly
from sprites import Character, Rock, Bird, Cactus
from utils import draw_scaled_image


class DesertAdventure:
    """Class to manage the desert adventure game."""
    def __init__(self):
        pygame.init()

        # Screen and settings
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Desert Adventure")
        self.clock = pygame.time.Clock()
        self.running = True


        # Game states
        self.state = "start"  # Can be "start", "settings", or "game"


        # Load images for interface
        self.background_img = pygame.transform.scale(
            pygame.image.load("C:/Users/JESTER/Downloads/bgfinal.png"), (SCREEN_WIDTH, SCREEN_HEIGHT)
        )
        self.button_img = pygame.transform.scale(
            pygame.image.load("C:/Users/JESTER/Downloads/PLAY NO TEXT.png"), (350, 170)
        )
        self.settings_img = pygame.transform.scale(
            pygame.image.load("C:/Users/JESTER/Downloads/SETTINGS BUTTON.png"), (100, 100)
        )


        # Button and settings positions
        self.button_x = (SCREEN_WIDTH - 260) // 2 -390
        self.button_y = SCREEN_HEIGHT // 2.3
        self.settings_x, self.settings_y = SCREEN_WIDTH - 120, 40


        # Font
        self.font_path = "C:/Users/JESTER/Programming3/python_work/pygame_finals/ka1.ttf"
        self.title_font = pygame.font.Font(self.font_path, 160)
        self.button_font = pygame.font.Font(self.font_path, 60)

        self.high_score = self.load_high_score()
        
        # Game attributes
        self.score = 0
        self.game_speed = 1
        self.character_speed = 10


        # Initialize game elements
        self.character = Character()
        self.rocks = pygame.sprite.Group()
        self.birds = pygame.sprite.Group()
        self.cacti = pygame.sprite.Group()


        # Background movement variables
        self.clouds_x = 0
        self.mountains_x = 0
        self.background_x = 0


        # Load and scale additional images
        self.background, self.clouds, self.mountains = load_images()


        # Spawn event timers
        self.rock_spawn_event = pygame.USEREVENT + 2
        self.bird_spawn_event = pygame.USEREVENT + 3
        self.cacti_spawn_event = pygame.USEREVENT + 1


        pygame.time.set_timer(self.rock_spawn_event, ROCK_SPAWN_INTERVAL)
        pygame.time.set_timer(self.bird_spawn_event, BIRD_SPAWN_INTERVAL)
        pygame.time.set_timer(self.cacti_spawn_event, CACTUS_SPAWN_INTERVAL)


        self.music_on = True
        self.sound_on = True

        self.game_over_font = pygame.font.Font(self.font_path, 100)
        self.button_font = pygame.font.Font(self.font_path, 60)


        self.yes_button = pygame.image.load("C:/Users/JESTER/Downloads/CONTINUE BUTTON.png").convert_alpha()
        self.no_button = pygame.image.load("C:/Users/JESTER/Downloads/EXIT BUTTON.png").convert_alpha()


        self.yes_button_rect = self.yes_button.get_rect(center=(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 100))
        self.no_button_rect = self.no_button.get_rect(center=(SCREEN_WIDTH // 2 + 150, SCREEN_HEIGHT // 2 + 97))
       
        pygame.mixer.init()  # Initialize the mixer for sound
        self.move_sound = pygame.mixer.Sound("C:/Users/JESTER/Downloads/space_ship_floating_sound_1.mp3")
        self.move_sound.set_volume(0.5)
        self.hit_sound = pygame.mixer.Sound("C:/Users/JESTER/Downloads/explosion.mp3")
        self.start_music = pygame.mixer.Sound("C:/Users/JESTER/Downloads/Cavernous_Desert02.mp3")
        self.game_music = pygame.mixer.Sound("C:/Users/JESTER/Downloads/game_music.mp3")
        self.game_over_music = pygame.mixer.Sound("C:/Users/JESTER/Downloads/game_over_bad_chest.mp3")
        self.start_button_sound = pygame.mixer.Sound("C:/Users/JESTER/Downloads/are you sure.mp3")
        self.music_on = True  # Flag to toggle music on and off
   
    # Play music for the start screen
        self.start_music.play(-1)
       
        self.start_time = pygame.time.get_ticks()


    def run_game(self):
        """Run the main game loop."""
        while self.running:
            self._check_events()
            if self.state == "start":
                self._draw_start_screen()
            elif self.state == "game":
                self._update_game()
                self._draw_screen()
            elif self.state == "game_over":
                self._draw_game_over_screen()
                for event in pygame.event.get():
                    self._handle_game_over_events(event)


            if not self.running:
                self.reset_high_score()
                pygame.mixer.music.stop()


            self.clock.tick(FPS)


    def _check_events(self):
        """Handle events for all states."""
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    self.running = False
            elif self.state == "start":
                self._handle_start_events(event)
            elif self.state == "game":
                self._handle_game_events(event)


    def _handle_start_events(self, event):
        """Handle events on the start screen."""
        if event.type == MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if self.button_x <= mouse_pos[0] <= self.button_x + 350 and self.button_y <= mouse_pos[1] <= self.button_y + 170:
                self.start_button_sound.play()
                self.state = "game"
                self.start_music.stop()
                if self.music_on:
                    self.game_music.play(-1)
            
    def _handle_game_events(self, event):
        """Handle events in the game."""
        if event.type == MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
    # Handle other game events
        elif event.type == self.rock_spawn_event:
            self._spawn_rock_or_cactus()
        elif event.type == self.bird_spawn_event:
            self._spawn_bird()


    def _draw_start_screen(self):
        """Draw the start screen."""
        self.screen.blit(self.background_img, (0, 0))
        title_surface = self.title_font.render("", True, (255,255,255))
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 3.1, SCREEN_HEIGHT // 3))
        self.screen.blit(title_surface, title_rect)


        # Draw play button with "START" text
        self.screen.blit(self.button_img, (self.button_x, self.button_y))
        button_text = self.button_font.render("Play",  True, (255,255,255))
        button_rect = button_text.get_rect(center=(self.button_x + 175, self.button_y + 90))
        self.screen.blit(button_text, button_rect)


        pygame.display.flip()

    def load_high_score(self):
        """Load the high score from a file."""
        if os.path.exists("high_score.txt"):
            with open("high_score.txt", "r") as file:
                return int(file.read())
        return 0  # Default high score if the file doesn't exist
    def reset_high_score(self):
        """Reset the high score to zero and save it to the file."""
        self.high_score = 0
        self.save_high_score()  # Save the reset value to the file



    def save_high_score(self):
        """Save the high score to a file."""
        with open("high_score.txt", "w") as file:
            file.write(str(self.high_score))

    def _update_game(self):
        """Update the main game elements."""
        if self.state == "paused":
            return
       
        keys = pygame.key.get_pressed()
        if keys[K_UP]:
            self.character.move("up")
            self.move_sound.play()
        if keys[K_DOWN]:
            self.character.move("down")
            self.move_sound.play()


        self.character.update()
        self.rocks.update(self.game_speed)
        self.birds.update(self.game_speed)
        self.cacti.update(self.game_speed)


        # Update score
        self.score = (pygame.time.get_ticks() - self.start_time) // 80

        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()

        self._adjust_game_speed()
        self._increase_difficulty


        # Move background layers
        self.mountains_x -= 1 * self.game_speed
        self.clouds_x -= 2 * self.game_speed


        if self.mountains_x <= -SCREEN_WIDTH:
            self.mountains_x = 0
        if self.clouds_x <= -SCREEN_WIDTH:
            self.clouds_x = 0


        if pygame.sprite.spritecollide(self.character, self.rocks, False) or \
           pygame.sprite.spritecollide(self.character, self.cacti, False) or \
           pygame.sprite.spritecollide(self.character, self.birds, False):
            self.hit_sound.play()
            self.move_sound.stop()
            pygame.mixer.music.pause()
            self.state = "game_over"


    def _adjust_game_speed(self):
        """Adjust the game speed based on the current score."""
        if self.score > 0 and self.score % 50 == 0: 
            self.game_speed += 1
            self._increase_difficulty




    def _draw_screen(self):
        """Draw the main game screen."""
    # Draw the scrolling background layers
        self.screen.blit(self.background, (self.background_x, 0))


    # Draw clouds
        self.screen.blit(self.clouds, (self.clouds_x, 0))
        self.screen.blit(self.clouds, (self.clouds_x + SCREEN_WIDTH, 0))


    # Draw mountains
        self.screen.blit(self.mountains, (self.mountains_x, SCREEN_HEIGHT - self.mountains.get_height()))
        self.screen.blit(self.mountains, (self.mountains_x + SCREEN_WIDTH, SCREEN_HEIGHT - self.mountains.get_height()))


    # Draw the character
        self.screen.blit(self.character.image, self.character.rect)


    # Draw obstacles
        self.rocks.draw(self.screen)
        self.cacti.draw(self.screen)
        self.birds.draw(self.screen)


    # Display the score
        score_text = self.button_font.render(f"{self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (900, 20))

        high_score_text = self.button_font.render(f"High Score: {self.high_score}", True, (255, 255, 255))
        self.screen.blit(high_score_text, (SCREEN_WIDTH - high_score_text.get_width() - 20, 20))
        pygame.display.flip()


    def _increase_difficulty(self):
        """Increase the game difficulty by increasing speed and reducing spawn intervals."""
       
        if self.score % 50 == 0:
            self.game_speed += 1  # Gradually increase the game speed as the score increases


        self.character_speed += 1
    # Adjust spawn intervals but don't let them go below the minimum threshold
        self.rock_spawn_interval = max(self.rock_spawn_event + 200, 5000)  # Minimum of 1500ms for rocks
        self.bird_spawn_interval = max(self.bird_spawn_event + 200, 4000)  # Minimum of 2000ms for birds
        self.cacti_spawn_interval = max(self.cacti_spawn_event + 100, 5500)  # Minimum of 1500ms for cacti


        pygame.time.set_timer(self.rock_spawn_event, self.rock_spawn_interval)
        pygame.time.set_timer(self.bird_spawn_event, self.bird_spawn_interval)
        pygame.time.set_timer(self.cacti_spawn_event, self.cacti_spawn_interval)


    def _spawn_rock_or_cactus(self):
        """Spawn either a rock or a cactus."""
        if random.choice([True, False]):
            rock = Rock()
            self.rocks.add(rock)
        else:
            cactus = Cactus()
            self.cacti.add(cactus)


    def _spawn_bird(self):
        """Spawn a new bird."""
        bird = Bird(SCREEN_WIDTH)
        self.birds.add(bird)


    def _draw_game_over_screen(self):
        """Draw the Game Over screen."""
        self.screen.fill((0, 0, 0))  # Dark background
        game_over_text = self.game_over_font.render("GAME OVER", True, (255, 255, 255))
        play_again_text = self.button_font.render("PLAY AGAIN?", True, (255, 255, 255))



        if self.music_on:
            self.game_music.stop()  # Stop the game music
            self.game_over_music.play(-1)


    # Center text
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        play_again_rect = play_again_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))


        self.screen.blit(game_over_text, game_over_rect)
        self.screen.blit(play_again_text, play_again_rect)


    # Draw buttons
        self.screen.blit(self.yes_button, self.yes_button_rect)
        self.screen.blit(self.no_button, self.no_button_rect)


        pygame.display.flip()


    def _handle_game_over_events(self, event):
        if event.type == MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if self.yes_button_rect.collidepoint(mouse_pos):
                self._restart_game()
                if self.score > self.high_score:
                    self.high_score = self.score
                self.save_high_score()  
            elif self.no_button_rect.collidepoint(mouse_pos):
                self.running = False


    def _restart_game(self):
        """Restart the game."""
        self.state = "game"
        self.score = 0
        self.character.reset_position()
        self.rocks.empty()
        self.birds.empty()
        self.cacti.empty()
        self.start_time = pygame.time.get_ticks()
        self.game_over_music.stop()


        if self.music_on:
            self.game_music.play(-1, 0, 1000)


if __name__ == "__main__":
    game = DesertAdventure()
    game.run_game()



