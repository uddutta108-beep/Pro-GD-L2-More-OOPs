import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
screen.fill("pink")

class Rect():
    def __init__(self, color, dimension):
        self.color = color
        self.dimension = dimension
        self.screen = screen

    def draw_rect(self):
        self.rect_draw = pygame.draw.rect(self.screen, self.color, self.dimension)

blueRect = Rect("blue",(300,400,200,210))
blueRect.draw_rect()

greenRect = Rect("green",(470,200,80,100))
greenRect.draw_rect()

redRect = Rect("red",(40,100,150,220))
redRect.draw_rect()

yellowRect = Rect("yellow",(500,20,280,140))
yellowRect.draw_rect()

brownRect = Rect("brown",(700,530,90,60))
brownRect.draw_rect()

























while True:
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        
