import pygame

def draw_scaled_image(image_path, width, height):
    """Load and scale an image to the specified width and height."""
    image = pygame.image.load(image_path)
    image = pygame.transform.scale(image, (width, height))
    return image
