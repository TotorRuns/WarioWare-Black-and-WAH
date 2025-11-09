# microgames/ninevolt/catch_the_disk.py
import pygame
import random
from engine.scene import Scene
from settings import *
from engine.utils import scale_to_fit

class CatchTheDisk(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.prompt = "Catch the disk!"
        self.disk_rect = pygame.Rect(0, 0, 80, 30) # Placeholder
        self.character_rect = pygame.Rect(0, 0, 100, 50) # Placeholder
        self.disk_speed = 400 * self.manager.speed
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0

        self.disk_image_raw = None
        self.character_image_raw = None

        # Load raw images and define display rects
        try:
            self.disk_image_raw = pygame.image.load(resource_path("Assets/images/9volt/disk.png")).convert_alpha()
            self.character_image_raw = pygame.image.load(resource_path("Assets/images/9volt/character.png")).convert_alpha()

            # Define display rects based on screen proportions
            disk_height = SCREEN_HEIGHT * 0.05
            self.disk_display_rect = pygame.Rect(0, 0, 100, disk_height) # Added placeholder width

            character_height = SCREEN_HEIGHT * 0.1
            self.character_display_rect = pygame.Rect(0, 0, 100, character_height) # Added placeholder width

        except (pygame.error, FileNotFoundError) as e:
            print(f"Error loading images for CatchTheDisk: {e}")

    def start(self):
        self.timer = 3.0 / self.manager.speed
        self.disk_speed = 400 * self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0

        # Scale and position disk
        if self.disk_image_raw:
            scaled_img, scaled_rect = scale_to_fit(self.disk_image_raw, self.disk_display_rect)
            self.disk_rect = scaled_rect
            self.disk_rect.midbottom = (random.randint(50, SCREEN_WIDTH - 50), 0)
        else:
            self.disk_rect.midbottom = (random.randint(50, SCREEN_WIDTH - 50), 0)

        # Scale and position character
        if self.character_image_raw:
            scaled_img, scaled_rect = scale_to_fit(self.character_image_raw, self.character_display_rect)
            self.character_rect = scaled_rect
            self.character_rect.midbottom = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 10)
        else:
            self.character_rect.midbottom = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 10)

    def update(self, dt, time_left=None):
        if self.state == "playing":
            if time_left is not None and time_left <= 0:
                self.end(False) # Failure due to timeout

            # Move disk
            self.disk_rect.y += self.disk_speed * dt

            # Move character with mouse
            mouse_x, _ = pygame.mouse.get_pos()
            self.character_rect.centerx = mouse_x

            # Collision check
            if self.character_rect.colliderect(self.disk_rect):
                self.end(True)

            # Missed disk
            if self.disk_rect.top > SCREEN_HEIGHT:
                self.end(False)
        elif self.state == "success" or self.state == "failure":
            self.end_timer -= dt
            if self.end_timer <= 0:
                self.manager.microgame_finished(self.state == "success", 'ninevolt')

    def draw(self, screen):
        screen.fill(NINEVOLT_BG_COLOR)

        if self.state == "playing":
            # Draw disk
            if self.disk_image_raw:
                scaled_img, scaled_rect = scale_to_fit(self.disk_image_raw, self.disk_rect) # Use disk_rect for target
                screen.blit(scaled_img, scaled_rect)
            else:
                pygame.draw.ellipse(screen, (200, 200, 0), self.disk_rect)

            # Draw character
            if self.character_image_raw:
                scaled_img, scaled_rect = scale_to_fit(self.character_image_raw, self.character_rect) # Use character_rect for target
                screen.blit(scaled_img, scaled_rect)
            else:
                pygame.draw.rect(screen, (0, 200, 200), self.character_rect)

            # Timer is now drawn by GameManager
            pass
        else:
            font = pygame.font.Font(None, 100)
            if self.state == "success":
                text = font.render("Success!", True, GREEN)
            else:
                text = font.render("Failure!", True, RED)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(text, text_rect)

    def end(self, success):
        if success:
            self.state = "success"
        else:
            self.state = "failure"
