#this code is writen by peisho wang
# code inspired by chris bradfield who was inspired sssby notch

import pygame as pg
from os import path
from settings import *
from sprites import *
from utils import *
import random as r

#imports the pygame, our game engine, very cool
#also imports everything from settings, another one of our files
# input (events): Keyboard, Mouse, right/left click, voice, power button, location, microphone
# Data types: boolean, interger, strings, JSON
#process: cursor position, position of player in game,score, enemy position, velocity, aim in fps \
# output: sounds, graphics, haptics, 
#ooh i changed something
#sources: pygame official update logs: https://www.pygame.org/docs/ref/sprite.html#pygame.sprite.collide_circle
#Game stuff:
#Goals: kill enemys, mine ores
#Rule: enemys only folow you when you are in thier range, you cant go through walls
#feedback: there are counters counting score for items and ores, mobs explode
#Freedom: you can mine ores and avoid mobs or other stuff

class Game:
    def __init__(self):
        #underscores mean special
        pg.init()
        #preps lots of game stuff like physics
        pg.mixer.init()
        #ititializes sound
        self.screen = pg.display.set_mode((WIDTH,HEIGHT))
        print ("game initiallized...........")
        # prints to confirm that the code is running
        pg.display.set_caption(TITLE)
        self.running = True
        self.playing = True
        self.room = int()
        self.ores = 0
        print('self.room = ',self.room)
        
        if self.room == 1:
            self.loadedroom = 'room1.txt'
        elif self.room == 2:
            self.loadedroom = 'room2.txt'
        elif self.room ==3:
            self.loadedroom = 'room3.txt'
        elif self.room == 4:
            self.loadedroom = 'roomfinal.txt'
        else:
            self.loadedroom = 'startingroom.txt'
            self.room = 0
        self.spawningmobs = True
        
        
        #promps the program to start running
        self.clock = pg.time.Clock()

    def load_data(self, map):
        self.game_dir = path.dirname(__file__)
        #fetches the name of the map file
        self.img_dir = path.join(self.game_dir, 'images')
        #fetches the images foldr
        self.snd_dir = path.join(self.game_dir, 'audio')
        #fetches the audio folder
        self.lvl_dir = path.join (self.game_dir, 'levels')
        self.pickup_snd = pg.mixer.Sound(path.join(self.snd_dir,"metalClick.ogg"))
        # sound handeling
        self.map = Map(path.join(self.lvl_dir, map))
        #fetc hes the map 

    def new(self, room):
        self.load_data(room)
        print(self.map.data)
        self.all_sprites = pg.sprite.LayeredUpdates()
        self.all_walls = pg.sprite.LayeredUpdates()
        self.all_mobs = pg.sprite.LayeredUpdates()
        self.all_collectables = pg.sprite.LayeredUpdates()
        self.all_ores = pg.sprite.LayeredUpdates()
        self.all_particles = pg.sprite.LayeredUpdates()
        self.all_players = pg.sprite.LayeredUpdates()
        self.all_gateways = pg.sprite.LayeredUpdates()
        self.all_aggros = pg.sprite.LayeredUpdates()
        self.all_traps = pg.sprite.LayeredUpdates()
        self.now = pg.time.get_ticks()
        # puts all the sprites in groups so twe can give the groups properties
        for row, tiles in enumerate(self.map.data):
            for col, tile, in enumerate (tiles):
                if tile == 'W':
                    ore = r.randint(1,15)
                    if ore == 1:
                        Wall(self,col,row)
                        Ores(self,col,row,'iron')
                    else:
                        Wall(self,col,row)
                if tile == 'P':
                    self.player = Player(self, col,row)
                    self.player.invulnrabilitytime = self.now
                if tile == '1':
                    self.mob = Mob(self, col,row)
                    self.aggro = Aggrorange (self, col, row, TILESIZE*5, self.mob, 0)
                if tile == '2':
                    self.mob2 = Mob2(self,col,row)
                    self.aggro = Aggrorange(self, col, row, TILESIZE*5, self.mob2, 0)
                if tile == 'B':
                    Collectable(self, col,row,'battery')
                if tile == "`":
                    Gateway(self,col,row)
                if tile == "R":
                    Ram(self,col,row, 'left')
                if tile == "T":
                    self.trap = Spiketrap(self,col*TILESIZE,row*TILESIZE)
                if self.room >= 4:
                    if self.spawningmobs == True:
                        mob1x = r.randint(2,31)
                        mob1y = r.randint(14,20)
                        self.mob = Mob(self,mob1x, mob1y)
                        self.aggro = Aggrorange(self,mob1x,mob1y, TILESIZE*5, self.mob, 0)
                        mob2x = r.randint(2,31)
                        mob2y = r.randint(14,20)
                        if mob2x != mob1x:
                            if mob2y != mob1y:
                                self.mob2 = Mob2(self,mob2x,mob2y)
                                self.aggro = Aggrorange(self, mob2x, mob2y, TILESIZE*5, self.mob2, 0)
                        trap1x = r.randint(2,31)
                        trap1y = r.randint(14,20)
                        if trap1x != mob1x or mob2x:
                            if trap1y != mob2y or mob1y:
                                self.trap = Spiketrap(self, trap1x*TILESIZE, trap1y*TILESIZE)
                        trap2x = r.randint(2,31)
                        trap2y = r.randint(14,20)
                        if trap2x != mob1x or mob2x or trap1x:
                            if trap2y != mob2y or mob1y or trap1x:
                                self.trap = Spiketrap(self, trap2x*TILESIZE, trap2y*TILESIZE)
                        self.spawningmobs = False
                        
        # checks the tile map for the characters and makes things based on the characters

        #reads the map text in order to put everything in the right place

    def run(self):
        self.playing=True
        while self.playing:
            self.dt = self.clock.tick(FPS) / 1000
            #sets the frame rate
            self.events()
            self.draw()
            self.update()
            #runs all of the programs
            if self.player.gameover == True:
                self.playing = False
            if self.player.transporting == True:
                self.playing = False
        #lets the program run the game window

    def events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                if self.playing:
                    self.playing = False
                self.running = False
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_t:
                    if self.player.traps >= 1:
                        self.player.traps -= 1
                        self.player.trapping = True
        #allows you to quit out of the code, everything is an event
    def draw_text(self, text, size, color, x, y):
        font_name = pg.font.match_font('arial')
        #sets the font to arial
        font = pg.font.Font(font_name, size)
        text_surface = font.render(text, True, color)
        #sets to color and what text there is
        text_rect = text_surface.get_rect()
        text_rect.midtop = (x,y)
        # sets the position
        self.screen.blit(text_surface,text_rect)
                #puts the thing where it is supposed to be

    def update(self):
        self.all_sprites.update()
        #causes the sprite to update, updating to a new position
        
        

    def draw(self):
        self.screen.fill(DGRAY)
        self.all_sprites.draw(self.screen)  
        # sets the backround color and draws the sprites
        self.draw_text("Frames per second: "+ str(floor(1/self.dt)), 24, WHITE, WIDTH/2, HEIGHT/4)
        self.draw_text(f"Ores: {self.ores}",24, WHITE, WIDTH/10, HEIGHT/8)
        self.draw_text(f"Traps: {self.player.traps}",24, WHITE, WIDTH/10, HEIGHT/12)
        self.draw_text(f"Room: {self.room+1}",24, WHITE, WIDTH/10, HEIGHT/18)

        # writes some text on the screen that track info
        pg.display.flip()
    def deathscreen(self):
        self.screen.fill(BLACK)
        self.draw_text("GAME OVER", 100, RED, WIDTH / 2, HEIGHT / 2)
        self.draw_text("Press a key to start", 75, WHITE, WIDTH / 2, HEIGHT * 3 / 4)
        pg.display.flip()
        self.inputwaiting()
    def show_start_screen(self):
        # add music for start screen here...
        pg.mixer.init()
        self.screen.fill(BLACK)
        self.draw_text("Peisho wang's robot game", 48, WHITE, WIDTH/2, HEIGHT/4)
        self.draw_text("WASD to move, T to place down traps", 48, WHITE, WIDTH/2, HEIGHT/2)
        self.draw_text("Press a key to start", 75, WHITE, WIDTH / 2, HEIGHT * 3 / 4)
        self.draw_text("Get as many ores as you can!",75, WHITE, WIDTH / 2, HEIGHT * 7/ 12)
        pg.display.flip()
        self.inputwaiting()
    def loadingscreen(self):
        self.screen.fill(BLACK)
        self.draw_text("loading new level", 100, BLUE, WIDTH / 2, HEIGHT / 2)
        self.draw_text("Press a key to start", 75, WHITE, WIDTH / 2, HEIGHT * 3 / 4)
        pg.display.flip()
        self.inputwaiting()

    def inputwaiting(self):
        pg.event.wait()
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    waiting = False
                    self.quit()
                if event.type == pg.KEYUP:
                    waiting = False
    

if __name__ == "__main__":
    #makes sure the file is the main file
    g = Game()
    # sets g to game, allows us to run the game
g.show_start_screen()

while g.running:
    g.spawningmobs = True
    if g.room == 0 :
        g.loadedroom = "startingroom.txt"
    if g.room == 1:
        g.loadedroom = 'room1.txt'
    if g.room == 2:
        g.loadedroom = 'room2.txt'
    if g.room ==3:
        g.loadedroom = 'room3.txt'
    if g.room >= 4:
        g.loadedroom = 'roomfinal.txt'
    g.new(g.loadedroom)
    g.run()
    if g.player.gameover == True:
        g.room = 0
        g.ores = 0
        g.deathscreen()
    if g.player.transporting == True:
        g.loadingscreen()
    #gets the code to start running
    