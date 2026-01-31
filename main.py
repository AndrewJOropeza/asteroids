import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Create the clock and dt variable
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    # This is your game loop
    while True:
        # 1. Log the state (required for Boot.dev tests)
        log_state()

        # 2. The Event Loop (Check for player input)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return  # This breaks the loop and closes the program

        updatable.update(dt)

        # 3. Draw the game
        screen.fill("black")  # Clear the screen with black

        for obj in drawable:
            obj.draw(screen)
        
        # 4. Refresh the display
        pygame.display.flip() # This pushes the drawing to the monitor

        # Step 5: Update the clock and calculate dt
        # .tick(60) returns the milliseconds since last call
        # We divide by 1000 to convert to seconds
        dt = clock.tick(60) / 1000
        
        # Temporary print to see it working (remove before final submission)
        # print(dt)

if __name__ == "__main__":
    main()