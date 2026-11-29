from pathlib import Path

import pygame

from utils import draw_scaled_image

ASSET_DIR = Path(__file__).resolve().parent
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
CHARACTER_IMAGE_PATH = ASSET_DIR / "CHARACTER.bmp"
BACKGROUND_IMAGE_PATH = ASSET_DIR / "desert_background.bmp"
CLOUDS_IMAGE_PATH = ASSET_DIR / "desert_clouds.bmp"
MOUNTAINS_IMAGE_PATH = ASSET_DIR / "desert_mountain.bmp"
GROUND_IMAGE_PATH = ASSET_DIR / "GROUND.bmp"
FONT_PATH = ASSET_DIR / "VCR_OSD_MONO_1.001.ttf"


def load_images():
    background = draw_scaled_image(BACKGROUND_IMAGE_PATH, SCREEN_WIDTH, SCREEN_HEIGHT)
    clouds = draw_scaled_image(CLOUDS_IMAGE_PATH, SCREEN_WIDTH, SCREEN_HEIGHT // 2)
    mountains = draw_scaled_image(MOUNTAINS_IMAGE_PATH, SCREEN_WIDTH, SCREEN_HEIGHT // 2)
    ground = draw_scaled_image(GROUND_IMAGE_PATH, SCREEN_WIDTH, 100)
    return background, clouds, mountains, ground
