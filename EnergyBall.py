import pygame
from math import sin
from math import cos
from math import radians
from math import atan2
from math import pi


class EnergyBall(pygame.sprite.Sprite):
    def __init__(self, img, xPos, yPos, width, height, displayWidth, displayHeight, energyVel):
        pygame.sprite.Sprite.__init__(self)
        self.image = img
        self.xPos = xPos
        self.yPos = yPos
        self.xPos_missile = xPos
        self.yPos_missile = yPos
        self.missileWidth = width
        self.missileHeight = height
        self.rect = self.image.get_rect()
        self.shoot = False
        self.missileAway = False
        self.explosion = False
        self.angle = 0
        self.missileVel = energyVel
        self.displayWidth = displayWidth
        self.displayHeight = displayHeight
        self.stop = False

    def move(self, velocityX, velocityY):
        if self.missileAway and not self.explosion and not self.stop:
            missileX = self.missileVel * cos(self.angle) + velocityX
            missileY = self.missileVel * sin(self.angle) + velocityY
            self.xPos_missile += missileX
            self.yPos_missile += missileY
            self.rect = self.rect.move(missileX, missileY)

            if self.xPos_missile < 0 or self.xPos_missile > self.displayWidth or self.yPos_missile < 0 or self.yPos_missile > self.displayHeight:
                self.reset()
                self.xPos_missile = 0
                self.yPos_missile = 0

        return self.xPos_missile, self.yPos_missile

    def do_shoot(self, shoot, monsterX, monsterY, monsterWidth, monsterHeight):
        self.shoot = shoot
        if self.shoot and not self.missileAway and not self.stop:
            self.missileAway = True
            self.xPos_missile = monsterX+monsterWidth/2-self.missileWidth/2
            self.yPos_missile = monsterY+monsterHeight/2-self.missileHeight/2
            self.angle = self.get_angle()
            self.rect = pygame.Rect(self.xPos_missile, self.yPos_missile, self.missileWidth, self.missileHeight)

    def reset(self):
        self.missileAway = False
        return self.missileAway

    def get_info(self):
        return self.missileAway

    def get_angle(self):
        angle = atan2(self.displayHeight/2-self.yPos_missile, self.displayWidth/2-self.xPos_missile)+pi
        return angle

    def stop_sprite(self):
        self.stop = True
