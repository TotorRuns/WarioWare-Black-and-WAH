import pygame
from settings import *
from game_manager import GameManager
from engine.sound import init_mixer, play_music, load_music
from engine.menu import Menu

class Game:
    def __init__(self):
        pygame.init()
        init_mixer()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("WarioWare: Black & Wah!")

        # Set window icon
        try:
            icon_image = pygame.image.load(resource_path("Assets/images/title/logo.png"))
            pygame.display.set_icon(icon_image)
        except (pygame.error, FileNotFoundError) as e:
            print(f"Error loading window icon: {e}")

        self.current_scene = Menu(self) # Start with the menu
        self.running = True
        self.clock = pygame.time.Clock()

    def start_game(self, game_type=None):
        self.current_scene = GameManager(self.screen, game_type)

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if hasattr(self.current_scene, 'handle_event'):
                    self.current_scene.handle_event(event)

            self.current_scene.update(dt)
            
            self.screen.fill(BLACK)
            self.current_scene.draw(self.screen)
            pygame.display.flip()

        pygame.quit()

if __name__ == '__main__':
    game = Game()
    game.run()
