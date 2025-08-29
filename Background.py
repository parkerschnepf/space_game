import pygame
from math import sin
from math import cos
from math import radians


class Background(pygame.sprite.Sprite):
    def __init__(self, img, xPos, yPos, width, height, accel, boostSpeed):
        pygame.sprite.Sprite.__init__(self)
        self.image2 = img.convert_alpha()
        self.xPos = xPos
        self.yPos = yPos
        self.width = width
        self.height = height
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.accel = accel
        self.boostSpeed = boostSpeed
        self.image = self.image2.subsurface((self.xPos, self.yPos, self.width, self.height))

    def move(self, boost, forward, back, angle, angleOffset, shipCollision):
        if not shipCollision:
            if forward and back:
                playerAccel = 0
            elif forward:
                playerAccel = self.accel
            elif back:
                playerAccel = -self.accel
            else:
                playerAccel = 0

            if boost and forward:
                velocityX = -(playerAccel + self.boostSpeed) * cos(radians(angle + angleOffset))
                velocityY = (playerAccel + self.boostSpeed) * sin(radians(angle + angleOffset))
            else:
                velocityX = -playerAccel*cos(radians(angle + angleOffset))
                velocityY = playerAccel*sin(radians(angle + angleOffset))
            try:
                self.xPos -= velocityX
                self.yPos -= velocityY
                #self.rect = self.rect.move(velocityX, velocityY)
                self.image = self.image2.subsurface((self.xPos, self.yPos, self.width, self.height))
            except ValueError:
                self.xPos += velocityX
                self.yPos += velocityY
                velocityX = 0
                velocityY = 0
                # self.rect = self.rect.move(velocityX, velocityY)
                self.image = self.image2.subsurface((self.xPos, self.yPos, self.width, self.height))
        else:
            playerAccel = 20
            velocityX = -playerAccel * cos(radians(angle + angleOffset))
            velocityY = playerAccel * sin(radians(angle + angleOffset))
            try:
                self.xPos -= velocityX
                self.yPos -= velocityY
                #self.rect = self.rect.move(velocityX, velocityY)
                self.image = self.image2.subsurface((self.xPos, self.yPos, self.width, self.height))
            except ValueError:
                self.xPos += velocityX
                self.yPos += velocityY
                velocityX = 0
                velocityY = 0
                # self.rect = self.rect.move(velocityX, velocityY)
                self.image = self.image2.subsurface((self.xPos, self.yPos, self.width, self.height))

        return [velocityX, velocityY]



    def get_position(self):
        return self.xPos, self.yPos
