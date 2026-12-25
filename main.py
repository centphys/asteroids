import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

# Ensures that the main function is called only when this file is run directly; it won't run if it's imported as a module
if __name__ == "__main__":
    main()
