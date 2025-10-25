import pygame

class game_screen:
    def __init__(self):
        size = (700, 500)

        pygame.init()
        self._screen = pygame.display.set_mode(size)
        pygame.display.set_caption("Game")

    @property
    def screen(self):
        return self._screen

    @screen.setter
    def screen(self,val):
        self._screen = val

    def start_screen(self):
        background_picture = pygame.image.load("resources/background.jpg")
        background_picture = pygame.transform.scale(background_picture, (700, 500))
        self._screen.blit(background_picture, (0, 0))
        pygame.display.flip()
