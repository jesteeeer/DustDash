import random
import sys

import pygame

from config import FONT_PATH, FPS, SCREEN_HEIGHT, SCREEN_WIDTH, load_images
from sprites import Bird, Cactus, Character, Rock


class DesertAdventure:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Dust Dash")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(str(FONT_PATH), 28)
        self.title_font = pygame.font.Font(str(FONT_PATH), 56)
        self.background, self.clouds, self.mountains, self.ground = load_images()

        self.running = True
        self.state = "start"
        self.score = 0
        self.game_speed = 1
        self.character = Character()
        self.rocks = pygame.sprite.Group()
        self.birds = pygame.sprite.Group()
        self.cacti = pygame.sprite.Group()
        self.clouds_x = 0
        self.mountains_x = 0
        self.ground_x = 0
        self.start_time = pygame.time.get_ticks()
        self.last_obstacle_time = self.start_time
        self.last_bird_time = self.start_time
        self.start_button = pygame.Rect(SCREEN_WIDTH // 2 - 125, SCREEN_HEIGHT // 2, 250, 70)
        self.restart_button = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 65, 300, 65)

    def run_game(self):
        while self.running:
            self._check_events()
            if self.state == "game":
                self._update_game()
                self._draw_game()
            elif self.state == "start":
                self._draw_start_screen()
            elif self.state == "paused":
                self._draw_pause_screen()
            else:
                self._draw_game_over_screen()
            self.clock.tick(FPS)

        pygame.quit()
        return 0

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif self.state == "start" and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    self._start_game()
                elif self.state == "game" and event.key == pygame.K_p:
                    self.state = "paused"
                elif self.state == "paused" and event.key in (pygame.K_p, pygame.K_RETURN):
                    self.state = "game"
                elif self.state == "game_over" and event.key in (pygame.K_r, pygame.K_RETURN):
                    self._start_game()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.state == "start" and self.start_button.collidepoint(event.pos):
                    self._start_game()
                elif self.state == "game_over" and self.restart_button.collidepoint(event.pos):
                    self._start_game()

    def _start_game(self):
        self.state = "game"
        self.score = 0
        self.game_speed = 1
        self.character.reset_position()
        self.rocks.empty()
        self.birds.empty()
        self.cacti.empty()
        self.start_time = pygame.time.get_ticks()
        self.last_obstacle_time = self.start_time
        self.last_bird_time = self.start_time

    def _update_game(self):
        keys = pygame.key.get_pressed()
        vertical_direction = int(keys[pygame.K_DOWN] or keys[pygame.K_s]) - int(
            keys[pygame.K_UP] or keys[pygame.K_w]
        )
        self.character.move(vertical_direction)

        now = pygame.time.get_ticks()
        self.score = (now - self.start_time) // 100
        self.game_speed = min(1 + self.score // 100, 4)
        obstacle_interval = max(1100, 2300 - self.score * 3)

        if now - self.last_obstacle_time >= obstacle_interval:
            self._spawn_rock_or_cactus()
            self.last_obstacle_time = now
        if now - self.last_bird_time >= max(1800, 3600 - self.score * 4):
            self.birds.add(Bird(SCREEN_WIDTH))
            self.last_bird_time = now

        self.rocks.update(self.game_speed)
        self.birds.update(self.game_speed)
        self.cacti.update(self.game_speed)

        self.clouds_x = (self.clouds_x - self.game_speed) % SCREEN_WIDTH
        self.mountains_x = (self.mountains_x - self.game_speed) % SCREEN_WIDTH
        self.ground_x = (self.ground_x - 4 * self.game_speed) % SCREEN_WIDTH

        if any(
            pygame.sprite.spritecollideany(self.character, group)
            for group in (self.rocks, self.birds, self.cacti)
        ):
            self.state = "game_over"

    def _spawn_rock_or_cactus(self):
        if random.choice((True, False)):
            self.rocks.add(Rock())
        else:
            self.cacti.add(Cactus())

    def _draw_background(self):
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.clouds, (-self.clouds_x, 0))
        self.screen.blit(self.clouds, (SCREEN_WIDTH - self.clouds_x, 0))
        mountain_y = SCREEN_HEIGHT - 250
        self.screen.blit(self.mountains, (-self.mountains_x, mountain_y))
        self.screen.blit(self.mountains, (SCREEN_WIDTH - self.mountains_x, mountain_y))
        ground_y = SCREEN_HEIGHT - self.ground.get_height()
        pygame.draw.rect(
        self.screen,
        (210, 145, 75),
        (0, ground_y, SCREEN_WIDTH, self.ground.get_height()),
        )


    def _draw_game(self):
        self._draw_background()
        self.screen.blit(self.character.image, self.character.rect)
        self.rocks.draw(self.screen)
        self.birds.draw(self.screen)
        self.cacti.draw(self.screen)
        self._draw_text(f"Score: {self.score}", (20, 20), self.font)
        self._draw_text("P: pause   Esc: quit", (20, 55), self.font)
        pygame.display.flip()

    def _draw_start_screen(self):
        self._draw_background()
        self._draw_text("DUST DASH", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3), self.title_font, center=True)
        pygame.draw.rect(self.screen, (116, 72, 39), self.start_button, border_radius=12)
        self._draw_text("START", self.start_button.center, self.font, center=True)
        self._draw_text(
            "Move with Up/Down or W/S. Avoid the obstacles.",
            (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 115),
            self.font,
            center=True,
        )
        self._draw_text("Press Enter or click START", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 155), self.font, center=True)
        pygame.display.flip()

    def _draw_pause_screen(self):
        self._draw_background()
        self.screen.blit(self.character.image, self.character.rect)
        self.rocks.draw(self.screen)
        self.birds.draw(self.screen)
        self.cacti.draw(self.screen)
        self._draw_text(f"Score: {self.score}", (20, 20), self.font)
        self._draw_text("P: pause   Esc: quit", (20, 55), self.font)
        self._draw_text(
        "GAME IS PAUSED",
        (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100),
        self.font,
        center=True,
        )
        pygame.display.flip()

    def _draw_game_over_screen(self):
        self._draw_background()
        self._draw_text("GAME OVER", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3), self.title_font, center=True)
        self._draw_text(f"Score: {self.score}", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), self.font, center=True)
        pygame.draw.rect(self.screen, (116, 72, 39), self.restart_button, border_radius=12)
        self._draw_text("PLAY AGAIN", self.restart_button.center, self.font, center=True)
        self._draw_text("Press R or Enter to restart", (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 155), self.font, center=True)
        pygame.display.flip()

    def _draw_text(self, text, position, font, center=False):
        rendered = font.render(text, True, (0, 0, 0))
        rect = rendered.get_rect()
        if center:
            rect.center = position
        else:
            rect.topleft = position
        self.screen.blit(rendered, rect)


if __name__ == "__main__":
    sys.exit(DesertAdventure().run_game())
