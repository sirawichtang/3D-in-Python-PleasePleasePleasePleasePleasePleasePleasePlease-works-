import pygame
import config
import system
import rendering
import time
import player

def main():
    quitting = False

    while not quitting:
        # start of frame time
        startTime = time.time()

        # game system
        system.screen.fill("Black")
        player.playerMovement()
        rendering.renderMap()
        pygame.display.flip()

        system.dt = time.time() - startTime # set delta time
        quitting = system.isQuit() # check for quit program


if __name__ == "__main__":
    main()

pygame.quit()
