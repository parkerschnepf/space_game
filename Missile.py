import pygame
from math import sin
from math import cos
from math import radians


class Missile(pygame.sprite.Sprite):
    def __init__(self, img, xPos, yPos, width, height, displayWidth, displayHeight, missileVel, explodeSprite):
        pygame.sprite.Sprite.__init__(self)
        self.image = img
        self.image2 = img
        self.xPos = xPos
        self.yPos = yPos
        self.xPos_missile = 0
        self.yPos_missile = 0
        self.missileWidth = width
        self.missileHeight = height
        self.rect = self.image.get_rect()
        self.shoot = False
        self.missileAway = False
        self.explosion = False
        self.angle = 0
        self.missileVel = missileVel
        self.displayWidth = displayWidth
        self.displayHeight = displayHeight
        self.explodeSprite = explodeSprite

    def rot_center(self):
        """rotate an image while keeping its center and size"""
        orig_rect = self.image2.get_rect()
        rot_image = pygame.transform.rotate(self.image2, self.angle)
        rot_rect = orig_rect.copy()
        rot_rect.center = rot_image.get_rect().center
        rot_image = rot_image.subsurface(rot_rect).copy()
        return rot_image

    def move(self, velocityX, velocityY):
        if self.missileAway and not self.explosion:
            missileX = self.missileVel * sin(radians(self.angle)) + velocityX
            missileY = self.missileVel * cos(radians(self.angle)) + velocityY
            self.xPos_missile += missileX
            self.yPos_missile += missileY
            self.image = self.rot_center()
            self.rect = self.rect.move(missileX, missileY)
            if self.xPos_missile < 0 or self.xPos_missile > self.displayWidth or self.yPos_missile < 0 or self.yPos_missile > self.displayHeight:
                self.reset()
                self.xPos_missile = 0
                self.yPos_missile = 0

    def do_shoot(self, shoot, angle):
        self.shoot = shoot
        if self.shoot and not self.missileAway:
            self.image = self.image2
            self.missileAway = True
            self.angle = angle
            self.xPos_missile = self.displayWidth/2 - self.missileWidth/2
            self.yPos_missile = self.displayHeight/2 - self.missileHeight/2
            self.rect = pygame.Rect(self.xPos_missile, self.yPos_missile, self.missileWidth, self.missileHeight)

        return self.missileAway, self.explosion

    def hit_object(self):
        self.explosion = True
        return self.explosion

    def explode(self, i, velocityX, velocityY):
        self.image = self.explodeSprite[i]
        self.xPos_missile += velocityX
        self.yPos_missile += velocityY
        self.rect = pygame.Rect(self.xPos_missile, self.yPos_missile, self.missileWidth,
                                self.missileHeight)

    def reset(self):
        self.missileAway = False
        self.explosion = False
        return self.missileAway, self.explosion

    def get_explodeLen(self):
        return len(self.explodeSprite)

    def get_info(self):
        return self.missileAway, self.explosion

