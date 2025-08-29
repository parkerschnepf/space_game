import pygame


class Meteor(pygame.sprite.Sprite):
    """Class representing Meteor objects"""

    def __init__(self, spriteNum, xPos, yPos, width, height, explodedSprite):
        pygame.sprite.Sprite.__init__(self)
        if spriteNum == 0:
            self.image = pygame.image.load('asteroid2.png').convert_alpha()
            self.health = 2
        elif spriteNum == 1:
            self.image = pygame.image.load('asteroid2.png').convert_alpha()
            self.health = 4
        else:
            self.image = pygame.image.load('asteroid3.png').convert_alpha()
            self.health = 6
        self.image = pygame.transform.scale(self.image, (width, height))
        self.xPos = xPos
        self.yPos = yPos
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.xPos, self.yPos, self.width, self.height)
        self.explodedSprite = explodedSprite

    def move(self, velocityX, velocityY):
        self.rect = self.rect.move(velocityX, velocityY)

    def take_damage(self, damage):
        self.health -= damage

    def get_health(self):
        return self.health

    def explode(self, i):
        self.image = self.explodedSprite[i]

    def get_explodeLen(self):
        return len(self.explodedSprite)