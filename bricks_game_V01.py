
import pygame, sys
from pygame.locals import *
import random as ran

import numpy as np


FPS = 30
bgcolor = (50, 50, 50)

pygame.init()

WIDTH, HEIGHT = 800, 600
pygame.display.set_caption('Bricks Game')

batLen = 120 
ballSize = 20

def main():
    global SURFACEWINDOW

    SURFACEWINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    gradientSurf = pygame.surface.Surface((WIDTH, HEIGHT))
    DisplayGradient(gradientSurf)
    
    score = 0
    fontF = pygame.font.Font(None, 30)

    # bat
    batx = WIDTH/2 - 60
    baty = HEIGHT - 30

    # ball  
    bpx = WIDTH/2 - 10
    bpy = HEIGHT - 60

    ballSpeed = 300
    bsx, bsy = (ballSpeed, ballSpeed)
    ballServed = False

    # drawBricks function
    #brickX = ran.randint(0, 6)
    #brickY = ran.randint(0, 10)
    bricks = drawBricks(6, 10)

    #mouse variables
    mx = 0
    my = HEIGHT - 30

    while True: # main game loop

        #SURFACEWINDOW.fill(bgcolor)
    
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()  
            elif event.type == MOUSEMOTION:
                mx, my = event.pos
                if (mx < WIDTH - batLen):
                    batx = mx
                else:
                    batx = WIDTH - batLen
            elif event.type == MOUSEBUTTONUP and not ballServed:
                ballServed = True
       
        SURFACEWINDOW.blit(gradientSurf, (0, 0))
        
        # draw the bat
        bat = pygame.draw.rect(SURFACEWINDOW, pygame.Color(250, 150, 150), [batx, baty , batLen, 20], 0, 5)

        # draw the ball
        ball = pygame.draw.rect(SURFACEWINDOW, pygame.Color(150, 240, 150), [bpx, bpy, ballSize, ballSize], 0, 10)

        # draw the bricks
        for b in bricks:
            pygame.draw.rect(SURFACEWINDOW , pygame.Color(240, 180, 180), [*b], 0, 2)

        #drawing the score
        scoreText = fontF.render('Score  ' + str(score), True, pygame.Color(180, 250, 180))
        SURFACEWINDOW.blit(scoreText, (24, 24))

        time_passed = clock.tick(FPS)
        time_passed_seconds = time_passed / 1000.0


        #serving the ball
        if ballServed:
            bpx += bsx * time_passed_seconds
            bpy += bsy * time_passed_seconds

        # ball boundaries
        if bpx > WIDTH - ballSize:
            bpx = WIDTH - ballSize
            bsx = -bsx
        elif bpx < 0:
            bpx = 0
            bsx = -bsx

        # reset game if the ball hit bottom 
        if bpy > HEIGHT - ballSize:
            ballServed = False
            bpx = WIDTH/2 - 10
            bpy = HEIGHT - 60
            ballSpeed = 300
            bsx, bsy = (ballSpeed, ballSpeed)
            bricks = drawBricks(6, 10) # drawBricks function
            score = 0      
        elif bpy < 0:
            bsy = -bsy
            bpy = 0
        
        if len(bricks) <= 0:
            ballServed = False
            bpx = WIDTH/2 - 10
            bpy = HEIGHT - 60
            ballSpeed = 300
            bsx, bsy = (ballSpeed, ballSpeed)
            bricks = drawBricks(6, 10) # drawBricks function
            score += 0 

        # ball collition with bat
        if ball.colliderect(bat):
            bpy = baty - ballSize
            bsy = -bsy

        # brick collition
        brickHitIndex = ball.collidelist(bricks)
        if brickHitIndex >= 0:
            hb = bricks[brickHitIndex]
            mx = bpx
            my = bpy
            if mx > hb.x + hb.width or mx < hb.x:
                bsx = -bsx
            else:
                bsy = -bsy
            del (bricks[brickHitIndex])
            score += 1

        pygame.display.update()
        #clock.tick(30)

def drawBricks(rows, columns): # drawBricks function
    bricks = []
    for y in range(rows):
        bricky = (y * 22) + 75
        for x in range(columns):
            brickx = (x * 38) + 200
            width = 31
            height = 16
            rect = Rect(brickx, bricky, width, height)
            bricks.append(rect)
    return bricks

def VertGradientColumn(surf, topcolor, bottomcolor):
    "creates a new 3d vertical gradient array"
    topcolor = np.array(topcolor, copy=False)
    bottomcolor = np.array(bottomcolor, copy=False)
    diff = bottomcolor - topcolor
    width, height = surf.get_size()
    # create array from 0.0 to 1.0 triplets
    column = np.arange(height, dtype="float") / height
    column = np.repeat(column[:, np.newaxis], [3], 1)
    # create a single column of gradient
    column = topcolor + (diff * column).astype("int")
    # make the column a 3d image column by adding X
    column = column.astype("uint8")[np.newaxis, :, :]
    # 3d array into 2d array
    return pygame.surfarray.map_array(surf, column)


def DisplayGradient(surf):
    "choose random colors and show them"
    #colors = np_random.randint(0, 255, (2, 3))
    colors = [[25, 20,  30],
        [ 89, 80, 180]]
    column = VertGradientColumn(surf, colors[0], colors[1])
    pygame.surfarray.blit_array(surf, column)
    pygame.display.flip()
    print(colors)


if __name__ == '__main__':
    main()
