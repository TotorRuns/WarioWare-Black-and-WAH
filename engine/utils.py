import pygame

def scale_to_fit(image, rect):
    """Scales a pygame surface to fit inside a rect, preserving aspect ratio."""
    img_rect = image.get_rect()
    scale_factor = min(rect.width / img_rect.width, rect.height / img_rect.height)
    new_size = (int(img_rect.width * scale_factor), int(img_rect.height * scale_factor))
    scaled_image = pygame.transform.smoothscale(image, new_size)
    new_rect = scaled_image.get_rect(center=rect.center)
    return scaled_image, new_rect
