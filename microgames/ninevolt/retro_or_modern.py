# microgames/ninevolt/retro_or_modern.py
import pygame
import random
from engine.scene import Scene
from settings import *

class RetroOrModern(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.prompt = "Retro or modern?"
        self.games = [
            ("Super Mario Bros. (NES, 1985)", "retro"),
            ("The Legend of Zelda (NES, 1986)", "retro"),
            ("Metroid (NES, 1986)", "retro"),
            ("Donkey Kong (Arcade/NES, 1981/1983)", "retro"),
            ("Super Mario World (SNES, 1990)", "retro"),
            ("The Legend of Zelda: A Link to the Past (SNES, 1991)", "retro"),
            ("Super Metroid (SNES, 1994)", "retro"),
            ("Kirby's Adventure (NES, 1993)", "retro"),
            ("Pokémon Red and Blue (Game Boy, 1996)", "retro"),
            ("Mario Kart 64 (Nintendo 64, 1996)", "retro"),
            ("The Legend of Zelda: Ocarina of Time (Nintendo 64, 1998)", "retro"),
            ("Super Smash Bros. (Nintendo 64, 1999)", "retro"),
            ("Luigi's Mansion (GameCube, 2001)", "retro"),
            ("Metroid Prime (GameCube, 2002)", "retro"),
            ("The Legend of Zelda: The Wind Waker (GameCube, 2002)", "retro"),
            ("The Legend of Zelda: Breath of the Wild (Switch, 2017)", "modern"),
            ("Super Mario Odyssey (Switch, 2017)", "modern"),
            ("Animal Crossing: New Horizons (Switch, 2020)", "modern"),
            ("Splatoon 3 (Switch, 2022)", "modern"),
            ("Super Smash Bros. Ultimate (Switch, 2018)", "modern"),
            ("Metroid Dread (Switch, 2021)", "modern"),
            ("The Legend of Zelda: Tears of the Kingdom (Switch, 2023)", "modern"),
            ("Mario Kart 8 Deluxe (Switch, 2017)", "modern"),
            ("Pokémon Scarlet and Violet (Switch, 2022)", "modern"),
            ("Super Mario Bros. Wonder (Switch, 2023)", "modern"),
            ("Pikmin 4 (Switch, 2023)", "modern"),
            ("Luigi's Mansion 3 (Switch, 2019)", "modern"),
        ]
        self.game_title = None
        self.answer = None
        self.retro_button = pygame.Rect(0, 0, 150, 80)
        self.modern_button = pygame.Rect(0, 0, 150, 80)
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0

    def start(self):
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0
        self.game_title, self.answer = random.choice(self.games)
        self.retro_button.midtop = (SCREEN_WIDTH // 3, SCREEN_HEIGHT * 2 // 3)
        self.modern_button.midtop = (SCREEN_WIDTH * 2 // 3, SCREEN_HEIGHT * 2 // 3)

    def update(self, dt, time_left=None):
        if self.state == "playing":
            if time_left is not None and time_left <= 0:
                self.end(False) # Failure due to timeout

            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if mouse_pressed[0]:
                if self.retro_button.collidepoint(mouse_pos):
                    self.end(self.answer == "retro")
                elif self.modern_button.collidepoint(mouse_pos):
                    self.end(self.answer == "modern")
        elif self.state == "success" or self.state == "failure":
            self.end_timer -= dt
            if self.end_timer <= 0:
                self.manager.microgame_finished(self.state == "success", 'ninevolt')

    def draw(self, screen):
        screen.fill(NINEVOLT_BG_COLOR)

        if self.state == "playing":
            # Draw game title
            font_size = 60
            if len(self.game_title) > 30: # Adjust threshold as needed
                font_size = 40
            font = pygame.font.Font(None, font_size)
            text = font.render(self.game_title, True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
            screen.blit(text, text_rect)

            # Draw buttons
            pygame.draw.rect(screen, BLACK, self.retro_button)
            pygame.draw.rect(screen, BLACK, self.modern_button)
            font = pygame.font.Font(None, 50)
            retro_text = font.render("Retro", True, WHITE)
            modern_text = font.render("Modern", True, WHITE)
            retro_rect = retro_text.get_rect(center=self.retro_button.center)
            modern_rect = modern_text.get_rect(center=self.modern_button.center)
            screen.blit(retro_text, retro_rect)
            screen.blit(modern_text, modern_rect)

            # Timer is now drawn by GameManager
            pass

    def end(self, success):
        if success:
            self.state = "success"
        else:
            self.state = "failure"
