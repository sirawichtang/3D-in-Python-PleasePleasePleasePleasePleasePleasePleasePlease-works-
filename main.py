import pygame
import config
import system
import rendering


def main():
    quitting = False

    while not quitting:
        system.screen.fill("Black")
        rendering.renderMap()
        pygame.display.flip()

        quitting = system.isQuit()


if __name__ == "__main__":
    main()

pygame.quit()
