import random

import pygame

from config import (
    CHARACTER_IMAGE_PATH,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)


class Character(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(str(CHARACTER_IMAGE_PATH)).convert_alpha()
        self.image = pygame.transform.scale(self.image, (100, 145))
        self.rect = self.image.get_rect()
        self.rect.left = 100
        self.rect.bottom = SCREEN_HEIGHT - 100
        self.speed = 10

    def move(self, direction):
        self.rect.y += self.speed * direction
        self.rect.top = max(0, self.rect.top)
        self.rect.bottom = min(SCREEN_HEIGHT - 100, self.rect.bottom)

    def reset_position(self):
        self.rect.left = 100
        self.rect.bottom = SCREEN_HEIGHT - 100


class _Obstacle(pygame.sprite.Sprite):
    def __init__(self, size, color, y):
        super().__init__()
        self.image = pygame.Surface(size, pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.left = SCREEN_WIDTH
        self.rect.bottom = y
        self.speed = 5
        self.color = color

    def update(self, speed_multiplier):
        self.rect.x -= self.speed * speed_multiplier
        if self.rect.right < 0:
            self.kill()


class Rock(_Obstacle):
    def __init__(self):
        super().__init__((58, 42), (105, 91, 77), SCREEN_HEIGHT - 100)
        points = [(2, 39), (10, 13), (24, 2), (43, 7), (57, 34), (48, 41)]
        pygame.draw.polygon(self.image, self.color, points)
        pygame.draw.polygon(self.image, (65, 57, 51), points, 3)


class Cactus(_Obstacle):
    def __init__(self):
        super().__init__((42, 78), (47, 119, 57), SCREEN_HEIGHT - 100)
        pygame.draw.rect(self.image, self.color, (15, 5, 13, 73), border_radius=5)
        pygame.draw.rect(self.image, self.color, (2, 28, 16, 10), border_radius=4)
        pygame.draw.rect(self.image, self.color, (2, 21, 9, 20), border_radius=4)
        pygame.draw.rect(self.image, self.color, (26, 42, 14, 10), border_radius=4)
        pygame.draw.rect(self.image, self.color, (31, 32, 9, 20), border_radius=4)


class Bird(_Obstacle):
    def __init__(self, xpos=None):
        super().__init__((64, 42), (64, 52, 48), random.randint(100, SCREEN_HEIGHT // 2))
        if xpos is not None:
            self.rect.left = xpos
        pygame.draw.ellipse(self.image, self.color, (14, 14, 39, 20))
        pygame.draw.polygon(self.image, self.color, [(18, 19), (1, 2), (8, 28)])
        pygame.draw.polygon(self.image, self.color, [(31, 20), (43, 1), (45, 27)])
        pygame.draw.polygon(self.image, self.color, [(49, 18), (63, 23), (49, 28)])


