


from time import time
import pgzrun #import pygame
import random #importing random
TITLE="Connecting Satellites" #creating a title
WIDTH=600 #setting the wdith of the screen
HEIGHT=400 #setting the height of the screen
lines=[]
totaltime=0
endtime=0
startime=0
satellites=[]
nextsatel=0
satelnum=8
def createsatel():
    for i in range(0,8):
        satellite=Actor("sate.png")
        satellite.pos=random.randint(40, WIDTH-40), random.randint(40, HEIGHT-40)
        satellites.append(satellite)
    startime=time()


def draw(): #creating a draw function
    global totaltime
    screen.clear() #creating the screen
    screen.fill(color="light blue") #setting the screen colour
    screen.blit("space.png",(0,0))
    number=1
    for i in satellites:#drawing all satelites one by one
        screen.draw.text(str(number),(i.pos[0],i.pos[1]+20))#places the numbers next to the satellite from behind the satellite
        i.draw()
        number=number+1#after drawing every satelite the number will increase by 1
    
    for i in lines:
        screen.draw.line(i[0],i[1],"white")
    if nextsatel<satelnum:
        totaltime=time()-startime
        screen.draw.text(str(totaltime),(50,50))
    else:
        screen.draw.text(str(totaltime),(50,50))
def update():
    pass

def on_mouse_down(pos):#function to track where we are clicking
    global nextsatel,lines
    if nextsatel<satelnum:
        if satellites[nextsatel].collidepoint(pos):
            if nextsatel:
                lines.append((satellites[nextsatel-1].pos, satellites[nextsatel].pos))
            nextsatel=nextsatel+1
        else:
            lines=[]
            nextsatel=0#if you click the wrong place the lines will dissapear    
createsatel()





pgzrun.go()