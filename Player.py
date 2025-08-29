import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, img, xPos, yPos, width, height, angle, angOffset, angleSpeed, playerHP, boostJuice, boostUsage, rotateCCW, rotateCW, explodedSprite):
        pygame.sprite.Sprite.__init__(self)
        self.image = img.convert_alpha()
        self.image2 = img.convert_alpha()
        self.xPos = xPos
        self.yPos = yPos
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.xPos, self.yPos, self.width, self.height)
        self.angle = angle
        self.angleOffset = angOffset
        self.angleSpeed = angleSpeed
        self.boostJuice = boostJuice
        self.boostUsage = boostUsage
        self.rotateCCW = rotateCCW
        self.rotateCW = rotateCW
        self.health     = playerHP
        self.explodedSprite = explodedSprite

    def rot_center(self):
        """rotate an image while keeping its center and size"""
        orig_rect = self.image2.get_rect()
        rot_image = pygame.transform.rotate(self.image2, self.angle)
        rot_rect = orig_rect.copy()
        rot_rect.center = rot_image.get_rect().center
        rot_image = rot_image.subsurface(rot_rect).copy()
        return rot_image

    def spin_dir(self, CCW, CW):
        self.rotateCCW = CCW
        self.rotateCW = CW
        self.spin()

    def spin(self):
        if self.rotateCCW and self.rotateCW:
            angleVel    = 0
        elif self.rotateCCW:
            angleVel    = self.angleSpeed
        elif self.rotateCW:
            angleVel    = -self.angleSpeed
        else:
            angleVel    = 0
        self.angle += angleVel
        self.image = self.rot_center()

    def get_angle(self):
        return [self.angle, self.angleOffset]

    def get_hit(self):
        self.health -= 5
        return self.health

    def explode(self, i):
        self.image = self.explodedSprite[i]

    def get_explodeLen(self):
        return len(self.explodedSprite)