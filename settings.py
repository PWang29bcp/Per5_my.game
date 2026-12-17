import pygame as pg

#general settings
WIDTH = 1024
HEIGHT = 768 
TITLE = "pwangs epic robot game"
TILESIZE = 32
FPS = 30

#enemy settings
ENEMY_SPEED = 1
MOB_HIT_RECT = pg.Rect(0,0, TILESIZE-5, TILESIZE-5)
MOB2_HIT_RECT = pg.Rect(0,0, TILESIZE-5, TILESIZE-5)
RAM_HIT_RECT = pg.Rect(0,0, TILESIZE*2-5, TILESIZE*2-5)
RAM_SPEED = 0.5
RAM_FRIC = 0
MOB_FRIC = -0.08

#player settings
PLAYER_SPEED=1
PLAYER_MAX_SPEED = 200
PLAYER_HIT_RECT = pg.Rect(0,0, TILESIZE-5, TILESIZE-5)
PLAYER_FRIC = -0.1


#colors
WHITE = (255,255,255)
BGCOLOR = (40,146,155)
PURPLE=(150, 50, 180)#purple backround filler
DGRAY=(50,50,50)#dark grey
GRAY=(140,140,155)#light grey
LGRAY=(198,198,206)#lighter grey
BLUE=(49,66,105)#blue
LBLUE=(73,106,170)#light blue
DBLUE=(41,65,81)# darker blue
BLACK=(0,0,0)#black
BROWN=(139,92,52)#brown
LBROWN=(198,150,57)# light brown
DCYAN=(35,89,98)#dark cyan
LCYAN=(51,187,17)#light cyan
CYAN=(40,146,155)#cyan
TAN=(239,207,139)
GREEN = (0,255,0)
RED = (255,0,0)
ORANGE = (255,140,0)
YELLOW = (239,204,0)