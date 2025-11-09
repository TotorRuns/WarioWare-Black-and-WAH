# microgames/wario/truth_or_lie.py
import pygame
import random
from engine.scene import Scene
from settings import *

class TruthOrLie(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.prompt = "Truth or lie?"
        self.statements = [
            # True statements
            ("I’m-a Wario, I’m-a gonna win!", True),
            ("Wahaha! All the treasure is mine!", True),
            ("Garlic makes me strong!", True),
            ("Nobody can beat Wario!", True),
            ("I’m the best!", True),
            ("Move it, weaklings!", True),
            ("I don’t need friends, I need gold!", True),
            ("My muscles are powered by money!", True),
            ("Losers give up, winners like Wario take everything!", True),
            ("Wahaha! Wario time!", True),
            # False statements
            ("I just want to help people!", False),
            ("Sharing is caring!", False),
            ("Mario deserves all the credit.", False),
            ("I don’t care about money.", False),
            ("Garlic? Yuck!", False),
            ("I’m on a diet.", False),
            ("Let’s be nice to everyone!", False),
            ("Luigi is stronger than me.", False),
            ("I’m afraid to get dirty.", False),
            ("Winning isn’t everything.", False),
        ]
        self.statement = None
        self.answer = None
        self.true_button = pygame.Rect(0, 0, 150, 80)
        self.false_button = pygame.Rect(0, 0, 150, 80)
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0

    def start(self):
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0
        self.statement, self.answer = random.choice(self.statements)
        self.true_button.midtop = (SCREEN_WIDTH // 3, SCREEN_HEIGHT * 2 // 3)
        self.false_button.midtop = (SCREEN_WIDTH * 2 // 3, SCREEN_HEIGHT * 2 // 3)

    def update(self, dt, time_left=None):
        if self.state == "playing":
            if time_left is not None and time_left <= 0:
                self.end(False) # Failure due to timeout

            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if mouse_pressed[0]:
                if self.true_button.collidepoint(mouse_pos):
                    self.end(self.answer == True)
                elif self.false_button.collidepoint(mouse_pos):
                    self.end(self.answer == False)
        elif self.state == "success" or self.state == "failure":
            self.end_timer -= dt
            if self.end_timer <= 0:
                self.manager.microgame_finished(self.state == "success", 'wario')

    def draw(self, screen):
        screen.fill(WARIO_BG_COLOR)

        if self.state == "playing":
            # Draw statement
            font_size = 60
            if len(self.statement) > 30: # Adjust threshold as needed
                font_size = 40
            font = pygame.font.Font(None, font_size)
            text = font.render(self.statement, True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
            screen.blit(text, text_rect)

            # Draw buttons
            pygame.draw.rect(screen, BLACK, self.true_button)
            pygame.draw.rect(screen, BLACK, self.false_button)
            font = pygame.font.Font(None, 50)
            true_text = font.render("True", True, WHITE)
            false_text = font.render("False", True, WHITE)
            true_rect = true_text.get_rect(center=self.true_button.center)
            false_rect = false_text.get_rect(center=self.false_button.center)
            screen.blit(true_text, true_rect)
            screen.blit(false_text, false_rect)

            # Timer is now drawn by GameManager
            pass

    def end(self, success):
        if success:
            self.state = "success"
        else:
            self.state = "failure"
