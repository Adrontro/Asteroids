import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state


def main():
	
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: 1280")
    print(f"Screen height: 720")
    
    while True:
    	log_state()
    	for event in pygame.event.get():
    		pass
    		screen.fill("black")
    		pygame.display.flip()
    	if event.type == pygame.QUIT:
       		return


if __name__ == "__main__":
    main()
