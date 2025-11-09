# engine/prompt_scene.py
import pygame
from engine.scene import Scene
from settings import *

class PromptScene(Scene):
    def __init__(self, manager, prompt, next_scene):
        super().__init__(manager)
        self.prompt = prompt
        self.next_scene = next_scene
        self.timer = 2.0 # 2 seconds

    def update(self, dt):
        self.timer -= dt
        if self.timer <= 0:
            self.manager.current_scene = self.next_scene
            self.manager.current_scene.start()

    def draw(self, screen):
        screen.fill(BLACK)
        font = pygame.font.Font(None, 80)
        text = font.render(self.prompt, True, WHITE)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(text, text_rect)
