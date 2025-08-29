import pygame
from math import sin
from math import cos
from math import radians


class Background_copy(pygame.sprite.Sprite):
    def __init__(self, img, xPos, yPos, width, height, accel, boostSpeed):
        pygame.sprite.Sprite.__init__(self)
        self.image = img.convert_alpha()
        self.xPos = xPos
        self.yPos = yPos
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.xPos, self.yPos, self.width, self.height)
        self.accel = accel
        self.boostSpeed = boostSpeed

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
            self.xPos -= velocityX
            self.yPos += velocityY
            self.rect = self.rect.move(velocityX, velocityY)
        else:
            playerAccel = 20
            velocityX = -playerAccel * cos(radians(angle + angleOffset))
            velocityY = playerAccel * sin(radians(angle + angleOffset))
            self.xPos -= velocityX
            self.yPos += velocityY
            self.rect = self.rect.move(velocityX, velocityY)

        return [velocityX, velocityY]


