import pygame
import random
import sys


pygame.init()


WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Sprites with Custom Color Change Event")


clock = pygame.time.Clock()


CHANGE_COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR_EVENT, 2000)  

class ColorSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.color = color
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=(x, y))

    def change_color(self):
        """Change sprite to a random color."""
        self.color = (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
        self.image.fill(self.color)


sprite1 = ColorSprite(200, HEIGHT // 2, 80, 80, (255, 0, 0))  
sprite2 = ColorSprite(400, HEIGHT // 2, 80, 80, (0, 0, 255))  


all_sprites = pygame.sprite.Group(sprite1, sprite2)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        
        if event.type == CHANGE_COLOR_EVENT:
            sprite1.change_color()
            sprite2.change_color()

    
    screen.fill((30, 30, 30))

   
    all_sprites.draw(screen)

  
    pygame.display.flip()

   
    clock.tick(60)
