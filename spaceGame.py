import pygame
import random
from math import ceil
from Meteor import Meteor
from Background import Background
from Player import Player
from Missile import Missile
from Bars import Bar
from Monster import Monster
from EnergyBall import EnergyBall

# Initialize modules (required before we're able to use them)
pygame.init()
# pygame.mixer.init()
pygame.font.init()

# Define Colors
green   = [0, 150, 0]
red     = [150, 0, 0]

# Define all sizes for sprites, backgrounds, and windows
displayWidth        = 1000
displayHeight       = 600
playerWidth         = 75
playerHeight        = 75
backgroundWidth     = 8000
backgroundHeight    = 8000
missileWidth        = 50
missileHeight       = 50
asteroidWidth       = 150
asteroidHeight      = 150

# Define game surface
gameDisplay = pygame.display.set_mode((displayWidth, displayHeight))
pygame.display.set_caption("Space Fight")

# Load images from file
playerImg       = pygame.image.load('spaceship2.png').convert_alpha()
playerImg       = pygame.transform.scale(playerImg, (playerWidth, playerHeight))
backgroundImg   = pygame.image.load('space_background.jpg').convert_alpha()
backgroundImg   = pygame.transform.scale(backgroundImg, (backgroundWidth, backgroundHeight))
missileImg      = pygame.image.load('missile.png').convert_alpha()
missileImg      = pygame.transform.scale(missileImg, (missileWidth, missileHeight))
explosion       = pygame.image.load('explosion_sheet.png').convert_alpha()
explosionSmall  = pygame.transform.scale(explosion, (missileWidth*6, missileHeight*6))
explosionLarge  = pygame.transform.scale(explosion, (asteroidWidth*6, asteroidHeight*6))
explosionPlayer = pygame.transform.scale(explosion, (playerWidth*6, playerHeight*6))
monsterImg      = pygame.image.load('Phantoon.png').convert_alpha()
monsterWidth, monsterHeight = monsterImg.get_size()
explosionMonster = pygame.transform.scale(explosion, (monsterWidth*6, monsterHeight*6))
energyBallImg   = pygame.image.load('energy_ball.png')
energyBallImg   = pygame.transform.scale(energyBallImg, (int(ceil(monsterWidth/3)), int(ceil(monsterWidth/3))))

explosionSmall_frames = []
explosionLarge_frames = []
explosionPlayer_frames = []
explosionMonster_frames = []

myfont = pygame.font.SysFont("Arial", 14, True)
health_text = myfont.render("Health", 1, (255, 255, 255))
meteor_text = myfont.render("Meteors Destroyed", 1, (255, 255, 255))

range1 = range(0, 6, 1)
range2 = range(0, 3, 1)
for i in range1:
    for j in range2:
        explosionSmall_frames.append(explosionSmall.subsurface((j*2*missileWidth, i*missileHeight, missileWidth, missileHeight)))
        explosionLarge_frames.append(explosionLarge.subsurface((j*2*asteroidWidth, i*asteroidHeight, asteroidWidth, asteroidHeight)))
        explosionPlayer_frames.append(explosionPlayer.subsurface((j*2*playerWidth, i*playerHeight, playerWidth, playerHeight)))
        explosionMonster_frames.append(
            explosionMonster.subsurface((j * 2 * monsterWidth, i * monsterHeight, monsterWidth, monsterHeight)))

# Define player variables such as speed and position
angOffset   = -90                               # angle offset to make Trig calculations easier
angle       = 0                                 # player's angle
angleSpeed  = 5                                 # max angular velocity rate
accel       = -30                                # player acceleration
boostSpeed  = -20                               # max speed while boosting
missileVel  = boostSpeed*2                      # define how fast missiles travel
monsterVel  = accel/5
xPos        = displayWidth/2 - playerWidth/2    # player x-position
yPos        = displayHeight/2 - playerHeight/2  # player y-position
screenX     = -displayWidth/2 + backgroundWidth/2    # Background's x-position
screenY     = -displayHeight/2 + backgroundHeight/2  # Background's y-position
playerHP    = 100   # player health
boostJuice  = 100   # amount of boost fuel
boostUsage  = 1     # boost fuel usage rate
energyBallVel = missileVel/2

# Define number of meteors in background and randomly place them
numMeteors  = 100
meteorGroup     = pygame.sprite.Group()
meteor      = [None] * numMeteors
meteorList  = range(0, numMeteors - 1, 1)
for num in meteorList:
    meteorX     = random.randint(round(-backgroundWidth/2), round(backgroundWidth/2))
    meteorY     = random.randint(round(-backgroundHeight/2), round(backgroundHeight/2))
    spriteNum   = random.randint(0, 2)
    meteor[num] = Meteor(spriteNum, meteorX, meteorY, asteroidWidth, asteroidHeight, explosionLarge_frames)
    pygame.sprite.spritecollide(meteor[num], meteorGroup, True)
    meteorGroup.add(meteor[num])

# Load music and start playing
pygame.mixer.music.load("Music2.ogg")
pygame.time.wait(3000)
pygame.mixer.music.play(-1)

# Define clock object to control Frame Rate
clock       = pygame.time.Clock()

# Define booleans to handle game events like key presses
gameExit    = False     # Set to true to exit game
rotateCCW   = False     # Set to true to rotate counter clockwise
rotateCW    = False     # Set to true to rotate clockwise
forward     = False     # Set to true to accelerate forward
back        = False     # Set to true to accelerate backward
shoot       = False     # Set to true to shoot
missileAway = False     # True while missile is off screen
missileAway2 = False     # True while missile is off screen
missileAway3 = False     # True while missile is off screen
missileExplode = False
missileExplode2 = False
missileExplode3 = False
boost       = False     # Set to true to boost
shipCollision=False     # Keeps track of when we hit something
playerDead  = False
byeBye      = False
energyBallAway = False
counter     = 0
counter2    = 0
counter3    = 0
killCounter = 0
kill_count_text = myfont.render(str(killCounter), 1, (255, 255, 255))
counter4    = 0
counter5    = 0
counter6    = 0
counter7    = 0
counter8    = 0

# Define sprites and sprite groups, these are what will get drawn onto the screen
backgroundGroup = pygame.sprite.Group()
playerGroup = pygame.sprite.Group()
missileGroup = pygame.sprite.Group()
missileGroup2 = pygame.sprite.Group()
missileGroup3 = pygame.sprite.Group()
statusBarGroup = pygame.sprite.Group()
monsterGroup = pygame.sprite.Group()
energyBallGroup = pygame.sprite.Group()
healthBar   = Bar(54, 10, 2, 15, playerHP, green)
boostBar    = Bar(500, 0, 2, 15, boostJuice, red)
missile     = Missile(missileImg, xPos, yPos, missileWidth, missileHeight, displayWidth, displayHeight, missileVel, explosionSmall_frames)
missile2     = Missile(missileImg, xPos, yPos, missileWidth, missileHeight, displayWidth, displayHeight, missileVel, explosionSmall_frames)
missile3     = Missile(missileImg, xPos, yPos, missileWidth, missileHeight, displayWidth, displayHeight, missileVel, explosionSmall_frames)
#background  = Background_copy(backgroundImg, screenX, screenY, backgroundWidth, backgroundHeight, accel, boostSpeed)
background  = Background(backgroundImg, screenX, screenY, displayWidth, displayHeight, accel, boostSpeed)
player      = Player(playerImg, xPos, yPos, playerWidth, playerHeight, angle, angOffset, angleSpeed, playerHP, boostJuice, boostUsage, rotateCCW, rotateCW, explosionPlayer_frames)
monster     = Monster(monsterImg, backgroundWidth/2, backgroundHeight/2, monsterWidth, monsterHeight, displayWidth, displayHeight, monsterVel, explosionMonster_frames)
energyBall  = EnergyBall(energyBallImg, backgroundWidth/2, backgroundHeight/2, monsterWidth/3, monsterHeight/3, displayWidth, displayHeight, energyBallVel)
backgroundGroup.add(background)
playerGroup.add(player)
missileGroup.add(missile)
missileGroup2.add(missile2)
missileGroup3.add(missile3)
statusBarGroup.add(healthBar)
monsterGroup.add(monster)
energyBallGroup.add(energyBall)
collision = pygame.sprite.collide_rect_ratio(.5)
collision2 = pygame.sprite.collide_rect_ratio(.6)


# This while-loop is where all of our game takes place
while not gameExit and not byeBye:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameExit = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                rotateCCW   = True
            if event.key == pygame.K_d:
                rotateCW    = True
            if event.key == pygame.K_w:
                forward     = True
            if event.key == pygame.K_s:
                back        = True
            if event.key == pygame.K_SPACE:
                shoot       = True
            if event.key == pygame.K_UP:
                boost       = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                rotateCCW   = False
            if event.key == pygame.K_d:
                rotateCW    = False
            if event.key == pygame.K_w:
                forward     = False
            if event.key == pygame.K_s:
                back        = False
            if event.key == pygame.K_SPACE:
                shoot       = False
            if event.key == pygame.K_UP:
                boost       = False

    player.spin_dir(rotateCCW, rotateCW)        # This function makes our player spin
    [angle, angleOffset] = player.get_angle()   # This function tells us what our ship's angle is

    velocityX, velocityY = background.move(boost, forward, back, angle, angleOffset, shipCollision)    # This function moves the background
    backgroundPosX, backgroundPosY = background.get_position()
    if shipCollision:
        counter3 += 1
        if counter3 == 5:
            counter3 = 0
            shipCollision = False
    missileAway, missileExplode = missile.get_info()
    missileAway2, missileExplode2 = missile2.get_info()
    missileAway3, missileExplode3 = missile3.get_info()
    if not missileAway and shoot:
        missileAway, missileExplode = missile.do_shoot(shoot, angle)    # This function lets us know if there's a missile currently on the screen
        shoot = False
    if not missileAway2 and shoot:
        missileAway2, missileExplode2 = missile2.do_shoot(shoot, angle)
        shoot = False
    if not missileAway3 and shoot:
        missileAway3, missileExplode3 = missile3.do_shoot(shoot, angle)
        shoot = False

    for meteor in meteorGroup.sprites():                      # This function moves all of the meteors we have
        meteor.move(velocityX, velocityY)
        if meteor.get_health() <= 0:
            meteor.explode(counter2)
            counter2 += 1
            if counter2 >= meteor.get_explodeLen():
                killCounter += 1
                kill_count_text = myfont.render(str(killCounter), 1, (255, 255, 255))
                meteor.kill()
                counter2 = 0
                print(len(meteorGroup.sprites()))
        if missileAway and not missileExplode:
            if collision.__call__(meteor, missile):
                meteor.take_damage(2)
                missileExplode = missile.hit_object()
        if missileAway2 and not missileExplode2:
            if collision.__call__(meteor, missile2):
                meteor.take_damage(2)
                missileExplode2 = missile2.hit_object()
        if missileAway3 and not missileExplode3:
            if collision.__call__(meteor, missile3):
                meteor.take_damage(2)
                missileExplode3 = missile3.hit_object()
        if meteor.get_health() > 0:
            if collision2.__call__(meteor, player):
                playerHP = player.get_hit()
                meteor.take_damage(1)
                if playerHP >= 0:
                    healthBar.change(playerHP)
                    shipCollision = True
                else:
                    playerDead = True

    if playerDead:
        player.explode(counter4)
        counter4 += 1
        if counter4 >= player.get_explodeLen():
            byeBye = True
            print("You died!!")

    if killCounter >= 2:
        monster_shoot = True
        monster.do_shoot(monster_shoot, backgroundPosX, backgroundPosY)
        monsterX, monsterY = monster.move(velocityX, velocityY, backgroundPosX, backgroundWidth)
        if monster.get_health() <= 0:
            monster.explode(counter7)
            counter7 += 1
            if counter7 >= monster.get_explodeLen():
                monster.kill()
                energyBall.kill()
                monster.stop_sprite()
                energyBall.stop_sprite()
                counter7 = 0
        if monster.get_health() > 0:
            if collision2.__call__(monster, player):
                playerHP = player.get_hit()
                if playerHP >= 0:
                    healthBar.change(playerHP)
                    shipCollision = True
                else:
                    playerDead = True
        if missileAway and not missileExplode:
            if collision.__call__(monster, missile):
                monster.take_damage(2)
                missileExplode = missile.hit_object()
        if missileAway2 and not missileExplode2:
            if collision.__call__(monster, missile2):
                monster.take_damage(2)
                missileExplode2 = missile2.hit_object()
        if missileAway3 and not missileExplode3:
            if collision.__call__(monster, missile3):
                monster.take_damage(2)
                missileExplode3 = missile3.hit_object()
        counter8 += 1
        if counter8 > 30:
            ballShoot = True
            energyBall.do_shoot(ballShoot, monsterX, monsterY, monsterWidth, monsterHeight)
            energyBallX, energyBallY = energyBall.move(velocityX, velocityY)
            if collision2.__call__(energyBall, player):
                playerHP = player.get_hit()
                if playerHP >= 0:
                    healthBar.change(playerHP)
                    shipCollision = True
                    energyBall.reset()
                else:
                    playerDead = True
            energyBallAway = energyBall.get_info()
            if not energyBallAway:
                counter8 = 0

    # Here we actually draw the sprites onto the screen
    backgroundGroup.draw(gameDisplay)
    meteorGroup.draw(gameDisplay)
    playerGroup.draw(gameDisplay)
    if killCounter >= 2:
        monsterGroup.draw(gameDisplay)
        if energyBallAway:
            energyBallGroup.draw(gameDisplay)
    if missileAway and not missileExplode:
        missile.move(velocityX, velocityY)  # This function moves our missiles
        missileGroup.draw(gameDisplay)
    elif missileExplode:
        missile.explode(counter, velocityX, velocityY)
        missileGroup.draw(gameDisplay)
        counter += 1
        if counter >= missile.get_explodeLen():
            missileAway, missileExplode = missile.reset()
            counter = 0
    if missileAway2 and not missileExplode2:
        missile2.move(velocityX, velocityY)  # This function moves our missiles
        missileGroup2.draw(gameDisplay)
    elif missileExplode2:
        missile2.explode(counter5, velocityX, velocityY)
        missileGroup2.draw(gameDisplay)
        counter5 += 1
        if counter5 >= missile2.get_explodeLen():
            missileAway2, missileExplode2 = missile2.reset()
            counter5 = 0
    if missileAway3 and not missileExplode3:
        missile3.move(velocityX, velocityY)  # This function moves our missiles
        missileGroup3.draw(gameDisplay)
    elif missileExplode3:
        missile3.explode(counter6, velocityX, velocityY)
        missileGroup3.draw(gameDisplay)
        counter6 += 1
        if counter6 >= missile3.get_explodeLen():
            missileAway3, missileExplode3 = missile3.reset()
            counter6 = 0

    gameDisplay.blit(health_text, (10, 10))
    gameDisplay.blit(meteor_text, (400, 10))
    gameDisplay.blit(kill_count_text, (530, 10))
    statusBarGroup.draw(gameDisplay)
    pygame.display.update()

    clock.tick(30)      # This sets the frame rate

pygame.quit()
quit()
