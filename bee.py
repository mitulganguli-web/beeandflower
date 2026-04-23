import pgzrun
from random import randint
import time


HEIGHT=450
WIDTH=550

score=0
game_over=False

bee=Actor("bee")
bee.pos=(50,50)

flower=Actor("flower")
flower.pos=(300,350)

def draw():
    screen.blit("land",(0,0))
    flower.draw()
    bee.draw()

    screen.draw.text("Score: "+str(score), color="black", topleft=(10,10))

    if game_over:

        screen.fill("blue")
        screen.draw.text("Time's up! Your final score is:"+str(score),color="red",fontsize=40,center=(WIDTH//2,HEIGHT//2))

def place_flower():
    flower.x=randint(50,WIDTH-50)
    flower.y=randint(36,HEIGHT-50)

def time_up():
    global game_over
    game_over=True

def update():
    global score

    if game_over:
        return
    
    if keyboard.left:
        bee.x-=2
    if keyboard.right:
        bee.x+=2
    if keyboard.up:
        bee.y-=2
    if keyboard.down:
        bee.y+=2

    if bee.colliderect(flower):
        place_flower()
        score=score+10
    
    clock.schedule(time_up, 60.0)
pgzrun.go()