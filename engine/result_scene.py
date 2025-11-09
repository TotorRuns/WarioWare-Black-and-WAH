import pygame
from engine.scene import Scene
from settings import WHITE, GREEN, RED, SCREEN_WIDTH, SCREEN_HEIGHT, FONT_LG, WARIO_BG_COLOR, NINEVOLT_BG_COLOR

class ResultScene(Scene):
    def __init__(self, manager, success, game_type=None):
        super().__init__(manager)
        self.success = success
        self.game_type = game_type
        self.display_time = 1.5 # Display for 1.5 seconds
        self.timer = self.display_time

    def update(self, dt, time_left=None):
        self.timer -= dt
        if self.timer <= 0:
            # Transition back to GameManager to load next microgame
            self.manager.load_next_microgame()

    def draw(self, screen):
        if self.game_type == 'wario':
            screen.fill(WARIO_BG_COLOR)
        elif self.game_type == 'ninevolt':
            screen.fill(NINEVOLT_BG_COLOR)
        else:
            screen.fill(BLACK) # Default background

        if self.success:
            text = FONT_LG.render("Success!", True, GREEN)
        else:
            text = FONT_LG.render("Failure!", True, RED)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(text, text_rect)
