# microgames/wario/spot_the_bright_one.py
import pygame
import random
from engine.scene import Scene
from settings import *

class SpotTheBrightOne(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.prompt = "Spot the bright one!"
        self.grid_size = 3
        self.shapes = []
        self.bright_one_index = 0
        self.timer = 3.0 / self.manager.speed # 3 seconds
        self.state = "playing"
        self.end_timer = 2.0 # 2 seconds

    def start(self):
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0
        self.shapes = []
        self.bright_one_index = random.randint(0, self.grid_size * self.grid_size - 1)
        
        shape_size = 100
        padding = 20
        grid_width = self.grid_size * shape_size + (self.grid_size - 1) * padding
        grid_height = self.grid_size * shape_size + (self.grid_size - 1) * padding
        start_x = (SCREEN_WIDTH - grid_width) // 2
        start_y = (SCREEN_HEIGHT - grid_height) // 2

        for i in range(self.grid_size * self.grid_size):
            row = i // self.grid_size
            col = i % self.grid_size
            x = start_x + col * (shape_size + padding)
            y = start_y + row * (shape_size + padding)
            rect = pygame.Rect(x, y, shape_size, shape_size)
            self.shapes.append(rect)

    def update(self, dt, time_left=None):
        if self.state == "playing":
            if time_left is not None and time_left <= 0:
                self.end(False) # Failure due to timeout

            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if mouse_pressed[0]: # Left mouse button
                for i, shape in enumerate(self.shapes):
                    if shape.collidepoint(mouse_pos):
                        if i == self.bright_one_index:
                            self.end(True) # Success
                        else:
                            self.end(False) # Failure
        elif self.state == "success" or self.state == "failure":
            self.end_timer -= dt
            if self.end_timer <= 0:
                self.manager.microgame_finished(self.state == "success", 'wario')

    def draw(self, screen):
        screen.fill(WARIO_BG_COLOR)

        if self.state == "playing":
            for i, shape in enumerate(self.shapes):
                color = WHITE if i == self.bright_one_index else BLACK
                pygame.draw.rect(screen, color, shape)

            # Timer is now drawn by GameManager
            pass


    def end(self, success):
        if success:
            self.state = "success"
        else:
            self.state = "failure"
