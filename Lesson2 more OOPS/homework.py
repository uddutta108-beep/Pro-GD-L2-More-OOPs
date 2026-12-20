import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode ((WIDTH, HEIGHT))
screen.fill ("pink")

class Circle():
    def __init__(self, color, centre, radius):
        self.color = color 
        self.centre = centre
        self.radius = radius
        self.screen = screen

    def draw_circle(self):
      self.circle_draw = pygame.draw.circle(self.screen, self.color, self.centre, self.radius)

blueCircle = Circle((0,0,255), (400,300), 50)
blueCircle.draw_circle()

redCircle = Circle((255,0,0), (700,100), 35)
redCircle.draw_circle()

greenCircle = Circle((0,255,0), (200,100), 65)
greenCircle.draw_circle()

blackCircle = Circle((0,0,0), (700,500), 20)
blackCircle.draw_circle()

whiteCircle = Circle((255,255,255), (200,500), 80)
whiteCircle.draw_circle()

while True:
    pygame.display.update()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()