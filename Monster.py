import pygame
from math import sin
from math import cos
from math import radians
from Missile import Missile


class Monster(Missile):
    def __init__(self, img, xPos, yPos, width, height, displayWidth, displayHeight, monsterVel, explodeSprite):
        Missile.__init__(self, img, xPos, yPos, width, height, displayWidth, displayHeight, monsterVel, explodeSprite)
        self.angle = -90
        self.health = 20
        self.stop = False

    def move(self, velocityX, velocityY, backgroundX, backgroundX_tot):
        if self.missileAway and not self.explosion and not self.stop:
            monsterX = self.missileVel * sin(radians(self.angle)) + velocityX
            monsterY = self.missileVel * cos(radians(self.angle)) + velocityY
            self.xPos_missile += monsterX
            self.yPos_missile += monsterY
            self.rect = self.rect.move(monsterX, monsterY)
            if self.xPos_missile + backgroundX > backgroundX_tot or self.xPos_missile + backgroundX < 0:
                self.reverse_dir()
        return self.xPos_missile, self.yPos_missile


    def do_shoot(self, shoot, backgroundX, backgroundY):
        self.shoot = shoot
        if self.shoot and not self.missileAway and not self.stop:
            self.missileAway = True
            self.xPos_missile = self.xPos - backgroundX
            self.yPos_missile = self.yPos - backgroundY
            self.rect = pygame.Rect(self.xPos_missile, self.yPos_missile, self.missileWidth, self.missileHeight)

    def reverse_dir(self):
        self.angle = -self.angle

    def take_damage(self, damage):
        self.health -= damage

    def get_health(self):
        return self.health

    def explode(self, i):
        self.image = self.explodeSprite[i]

    def get_position(self):
        return self.xPos_missile, self.yPos_missile

    def stop_sprite(self):
        self.stop = True
