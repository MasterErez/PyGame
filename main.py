import pygame

import game_screen


def main():
    screen = game_screen.game_screen()
    screen.start_screen()

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()

if __name__ == "__main__":
    main()