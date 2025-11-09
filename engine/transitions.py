# engine/transitions.py
import pygame
from settings import *

class Transition:
    def __init__(self, fade_speed):
        self.fade_speed = fade_speed
        self.fade_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.fade_surface.fill(BLACK)
        self.alpha = 0
        self.fading_out = False
        self.fading_in = False

    def fade_out(self):
        self.fading_out = True
        self.alpha = 0

    def fade_in(self):
        self.fading_in = True
        self.alpha = 255

    def update(self, dt):
        if self.fading_out:
            self.alpha += self.fade_speed * dt
            if self.alpha >= 255:
                self.alpha = 255
                self.fading_out = False
                return True # Fade out complete
        elif self.fading_in:
            self.alpha -= self.fade_speed * dt
            if self.alpha <= 0:
                self.alpha = 0
                self.fading_in = False
                return True # Fade in complete
        return False

    def draw(self, screen):
        if self.alpha > 0:
            self.fade_surface.set_alpha(self.alpha)
            screen.blit(self.fade_surface, (0, 0))
