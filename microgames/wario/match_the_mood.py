# microgames/wario/match_the_mood.py
import pygame
import random
from engine.scene import Scene
from settings import *
from engine.utils import scale_to_fit

class MatchTheMood(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.prompt = "Match the mood!"
        self.moods = ["happy", "sad", "angry", "surprised"]
        self.mood = None
        self.emoji_rect = pygame.Rect(0, 0, 150, 150)
        self.buttons = []
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0
        self.emoji_images_raw = {}

        # Load raw images
        try:
            mood_images_paths = {
                "happy": resource_path("Assets/images/wario/happy_emoji.png"),
                "sad": resource_path("Assets/images/wario/sad_emoji.png"),
                "angry": resource_path("Assets/images/wario/angry_emoji.png"),
                "surprised": resource_path("Assets/images/wario/surprised_emoji.png")
            }
            for mood, path in mood_images_paths.items():
                self.emoji_images_raw[mood] = pygame.image.load(path).convert_alpha()
        except (pygame.error, FileNotFoundError) as e:
            print(f"Error loading images for MatchTheMood: {e}")
            self.emoji_images_raw = {}

    def start(self):
        self.timer = 3.0 / self.manager.speed
        self.state = "playing"
        self.end_timer = 2.0
        self.mood = random.choice(self.moods)
        self.emoji_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3)
        
        mood_colors = {"happy": BLACK, "sad": BLACK, "angry": BLACK, "surprised": BLACK}
        shuffled_moods = random.sample(self.moods, len(self.moods)) # Shuffle moods for button order

        for i, mood_name in enumerate(shuffled_moods):
            x = (SCREEN_WIDTH // (len(self.moods) + 1)) * (i + 1)
            button_rect = pygame.Rect(0, 0, 150, 80)
            button_rect.midtop = (x, SCREEN_HEIGHT * 2 // 3)
            self.buttons.append({"rect": button_rect, "mood": mood_name, "color": mood_colors[mood_name]})

    def update(self, dt, time_left=None):
        if self.state == "playing":
            if time_left is not None and time_left <= 0:
                self.end(False) # Failure due to timeout

            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if mouse_pressed[0]:
                for button in self.buttons:
                    if button["rect"].collidepoint(mouse_pos):
                        self.end(self.mood == button["mood"])
        elif self.state == "success" or self.state == "failure":
            self.end_timer -= dt
            if self.end_timer <= 0:
                self.manager.microgame_finished(self.state == "success", 'wario')

    def draw(self, screen):
        screen.fill(WARIO_BG_COLOR)

        if self.state == "playing":
            # Draw emoji
            mood_image_raw = self.emoji_images_raw.get(self.mood)
            if mood_image_raw:
                scaled_img, scaled_rect = scale_to_fit(mood_image_raw, self.emoji_rect)
                screen.blit(scaled_img, scaled_rect)
            else:
                # Fallback drawing logic if images fail to load
                mood_colors = {"happy": YELLOW, "sad": BLUE, "angry": RED, "surprised": PURPLE}
                if self.mood in mood_colors:
                    pygame.draw.circle(screen, mood_colors[self.mood], self.emoji_rect.center, 75)
                    if self.mood == "happy":
                        pygame.draw.arc(screen, BLACK, self.emoji_rect.inflate(-50, -50), 3.14, 0, 5)
                    elif self.mood == "sad":
                        pygame.draw.arc(screen, BLACK, self.emoji_rect.inflate(-50, -50).move(0, 30), 0, 3.14, 5)
                    elif self.mood == "angry":
                        pygame.draw.line(screen, BLACK, (self.emoji_rect.centerx - 20, self.emoji_rect.centery - 10), (self.emoji_rect.centerx - 40, self.emoji_rect.centery - 30), 5)
                        pygame.draw.line(screen, BLACK, (self.emoji_rect.centerx + 20, self.emoji_rect.centery - 10), (self.emoji_rect.centerx + 40, self.emoji_rect.centery - 30), 5)
                    elif self.mood == "surprised":
                        pygame.draw.circle(screen, BLACK, self.emoji_rect.center, 20)

            # Draw buttons
            for button in self.buttons:
                pygame.draw.rect(screen, button["color"], button["rect"])
                font = pygame.font.Font(None, 30)
                text = font.render(button["mood"].capitalize(), True, WHITE)
                text_rect = text.get_rect(center=button["rect"].center)
                screen.blit(text, text_rect)

            # Timer is now drawn by GameManager
            pass

    def end(self, success):
        if success:
            self.state = "success"
        else:
            self.state = "failure"
