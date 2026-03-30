import pygame
pygame.init()
HEIGHT=500
WIDTH=500
screen= pygame.display.set_mode((WIDTH,HEIGHT))
imaged=pygame.image.load("images/bg.png")
imaged2=pygame.image.load("images/bob.png")
imagedGREG=pygame.image.load("images/greg.png")
rocketx=150
rockety=150
#print(pygame.font.get_fonts())
font=pygame.font.SysFont("georgia",50)
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                rockety-=20
            if event.key == pygame.K_s:
                rockety+=20
            if event.key == pygame.K_a:
                rocketx-=20
            if event.key == pygame.K_d:
                rocketx+=20
    rekt=pygame.Rect(rocketx,rockety,imaged2.get_width(),imaged2.get_height())
    rekt2=pygame.Rect(350,250,imagedGREG.get_width(),imagedGREG.get_height())
    if rockety>500:
        screen.blit(imaged,(0,0))
        text=font.render("Game over lozer!!!!!!!! ",True,"white")
        screen.blit(text,(10,250))
    elif rekt.bottom>rekt2.top and rekt.bottom<rekt2.top+10 and rekt.right>rekt2.left and rekt.left<rekt2.right:
        screen.blit(imaged,(0,0))
        tettheteddy=font.render("VICTORY!!",True,"white")
        screen.blit(tettheteddy,(10,250))
        pygame.display.update()
        pygame.time.delay(20000)
        running=False
    else:
        screen.blit(imaged,(0,0))
        screen.blit(imagedGREG,(350,250))
        screen.blit(imaged2,(rocketx,rockety)) 
    rockety+=0.1
    pygame.display.update()