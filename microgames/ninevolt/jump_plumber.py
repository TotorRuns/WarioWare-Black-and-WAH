# microgames/ninevolt/jump_plumber.py
import pygame
from engine.scene import Scene
from settings import *
from engine.utils import scale_to_fit

class JumpPlumber(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.prompt = "Jump!"
        self.plumber_rect = pygame.Rect(0, 0, 50, 100)
        self.obstacle_rect = pygame.Rect(0, 0, 50, 50)
        self.plumber_y_velocity = 0
        self.gravity = 2000
        self.jump_strength = -800
        self.is_jumping = False
        self.timer = 5.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0

        self.plumber_image_raw = None
        self.obstacle_image_raw = None

        # Load raw images
        try:
            self.plumber_image_raw = pygame.image.load(resource_path("Assets/images/9volt/plumber.png")).convert_alpha()
            self.obstacle_image_raw = pygame.image.load(resource_path("Assets/images/9volt/obstacle.png")).convert_alpha()
        except (pygame.error, FileNotFoundError) as e:
            print(f"Error loading images for JumpPlumber: {e}")

    def start(self):
        self.timer = 5.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0
        self.plumber_rect.midbottom = (SCREEN_WIDTH // 4, SCREEN_HEIGHT - 50)
        self.obstacle_rect.midbottom = (SCREEN_WIDTH + 100, SCREEN_HEIGHT - 50)
        self.plumber_y_velocity = 0
        self.is_jumping = False

    def update(self, dt, time_left=None):
        if self.state == "playing":
            if time_left is not None and time_left <= 0:
                self.end(False) # Failure due to timeout

            # Move obstacle
            self.obstacle_rect.x -= 400 * dt * self.manager.speed

            # Plumber jump
            mouse_pressed = pygame.mouse.get_pressed()
            if mouse_pressed[0] and not self.is_jumping:
                self.is_jumping = True
                self.plumber_y_velocity = self.jump_strength

            if self.is_jumping:
                self.plumber_y_velocity += self.gravity * dt
                self.plumber_rect.y += self.plumber_y_velocity * dt
                if self.plumber_rect.bottom >= SCREEN_HEIGHT - 50:
                    self.plumber_rect.bottom = SCREEN_HEIGHT - 50
                    self.is_jumping = False

            # Collision check
            if self.plumber_rect.colliderect(self.obstacle_rect):
                self.end(False) # Failure

            # Success condition
            if self.obstacle_rect.right < self.plumber_rect.left:
                self.end(True) # Success

        elif self.state == "success" or self.state == "failure":
            self.end_timer -= dt
            if self.end_timer <= 0:
                self.manager.microgame_finished(self.state == "success", 'ninevolt')

    def draw(self, screen):
        screen.fill(NINEVOLT_BG_COLOR)

        if self.state == "playing":
            # Draw ground
            pygame.draw.rect(screen, (100, 100, 100), (0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50))

            # Draw plumber
            if self.plumber_image_raw:
                scaled_img, scaled_rect = scale_to_fit(self.plumber_image_raw, self.plumber_rect)
                screen.blit(scaled_img, scaled_rect)
            else:
                pygame.draw.rect(screen, (255, 0, 0), self.plumber_rect)

            # Draw obstacle
            if self.obstacle_image_raw:
                scaled_img, scaled_rect = scale_to_fit(self.obstacle_image_raw, self.obstacle_rect)
                screen.blit(scaled_img, scaled_rect)
            else:
                pygame.draw.rect(screen, (0, 255, 0), self.obstacle_rect)

            # Timer is now drawn by GameManager
            pass

    def end(self, success):
        if success:
            self.state = "success"
        else:
            self.state = "failure"
