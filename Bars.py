import pygame


class Bar(pygame.sprite.Sprite):
    def __init__(self, xPos, yPos, width, height, stats, color):
        pygame.sprite.Sprite.__init__(self)
        self.color = color
        self.xPos = xPos
        self.yPos = yPos
        self.stats = stats
        self.width = width
        self.height = height
        self.image = pygame.Surface([self.width*self.stats, self.height])
        self.image.fill(self.color)
        self.rect = pygame.Rect(self.xPos, self.yPos, self.width*self.stats, self.height)

    def change(self, stats):
        self.stats = stats
        self.rect = pygame.Rect(self.xPos, self.yPos, self.width*self.stats, self.height)
        self.image = pygame.Surface([self.width*self.stats, self.height])
        if stats <= 20:
            self.image.fill([155, 0, 0])
        else:
            self.image.fill(self.color)