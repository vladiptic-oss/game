import pygame

class Camera:
    def __init__(self,width,height):
        self.width = width
        self.height = height
        self.offset = pygame.Vector2(0,0)
    def apply(self,rect):
        return rect.move(-round(self.offset.x), -round(self.offset.y))
    def update(self,target,screen_size):
        sw,sh = screen_size
        self.offset.x = target.centerx - sw / 2
        self.offset.y = target.centery - sh / 2