import pygame
pygame.init()
HEIGHT=500
WIDTH=500
screen= pygame.display.set_mode((WIDTH,HEIGHT))
imaged=pygame.image.load("Rocket Game ohhhhhhhhhhh/images/bg.png")
imaged2=pygame.image.load("Rocket Game ohhhhhhhhhhh/images/rocket.png")
rocketx=150
rockety=150
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                rockety-=10
    screen.blit(imaged,(0,0))
    screen.blit(imaged2,(rocketx,rockety))
    pygame.display.update()