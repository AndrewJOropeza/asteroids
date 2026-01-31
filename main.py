import pygame
from constants import *
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # This is your game loop
    while True:
        # 1. Log the state (required for Boot.dev tests)
        log_state()

        # 2. The Event Loop (Check for player input)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return  # This breaks the loop and closes the program

        # 3. Draw the game
        screen.fill("black")  # Clear the screen with black
        
        # 4. Refresh the display
        pygame.display.flip() # This pushes the drawing to the monitor

if __name__ == "__main__":
    main()