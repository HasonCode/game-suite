import pygame as py
import random
import time
import Utilities as util
import sys
import json
import math
py.init
sys.setrecursionlimit(10**8)
screeny = py.display.set_mode((500,600))
images = [py.image.load("Minesweeper\\1.png"),py.image.load("Minesweeper\\2.png"),py.image.load("Minesweeper\\3.png"),py.image.load("Minesweeper\\4.png"),
              py.image.load("Minesweeper\\5.png"),py.image.load("Minesweeper\\6.png"),py.image.load("Minesweeper\\7.png"),py.image.load("Minesweeper\\8.png"),
              py.image.load("Minesweeper\\pressedTile.png"),py.image.load("Minesweeper\\tile.png"),py.image.load("Minesweeper\\Flag.png"),py.image.load("Minesweeper\\mine.png"),
              py.image.load("Minesweeper\\Boom.png"),py.image.load("Minesweeper\\Loss Screen.png"),py.image.load("Minesweeper\\winscreen.png"),py.image.load("Minesweeper\\Stopwatch.png"),py.image.load("Minesweeper\\BigFlag.png")]
barImages = [py.image.load("Buttons\\Slider.png"),py.image.load("Buttons\\Bar.png")]
py.mixer.init()
py.font.init()
fonty = py.font.SysFont('comicsansms',24)
py.mixer.music.load("Minesweeper\\Smell of the Game.mp3")
mineCount = util.numberHolder(122)
barx = util.numberHolder(225)
barx2 =  util.numberHolder(225)
volume =  util.numberHolder(0.5)
class Tile:
    def mineCheck(self):
        mine_count=0
        low_row, low_col = self.cords[0]-1, self.cords[1]-1
        high_row, high_col = self.cords[0]+2, self.cords[1]+2
        if low_row<0: low_row=0
        if low_col<0: low_col=0
        if high_row>=len(self.tiles): high_row = len(self.tiles)
        if high_col>=len(self.tiles): high_col = len(self.tiles)
        for i in range(low_row,high_row,1):
            for j in range(low_col, high_col,1):
               if self.tiles[i][j].is_mine == 1 and (i,j)!=self.cords: mine_count+=1
        return mine_count
    
    def __init__(self, cords, is_mine, flagged, revealed, tiles, display):
        self.cords = cords
        self.is_mine = is_mine
        self.flagged = flagged
        self.revealed = revealed
        self.tiles=tiles
        self.surround_mine = 0 
        self.display = display
    def setRevealed(self, state):
        self.revealed=state
    def getRevealed(self):
        return self.revealed
    def setFlagged(self,state):
        self.flagged = state
    def updateMineCount(self):
        self.surround_mine=self.mineCheck()
    def load(self):
        if self.revealed:
            self.display.blit(images[8],(50+self.cords[1]*20,50+self.cords[0]*20))
            if self.is_mine:
                self.display.blit(images[12], (50+self.cords[1]*20+2, 50+self.cords[0]*20+2))
            elif self.surround_mine>0:
                self.display.blit(images[self.surround_mine-1], (50+self.cords[1]*20+2, 50+self.cords[0]*20+2)) 
        else:
            self.display.blit(images[9],(50+self.cords[1]*20,50+self.cords[0]*20))
            if self.flagged:
                self.display.blit(images[10], (50+self.cords[1]*20+2, 50+self.cords[0]*20+2))
            # elif self.is_mine == 1:
            #     self.display.blit(images[11],(50+self.cords[1]*20,50+self.cords[0]*20)) 
                     

def generateMines(click_region, mine_number, dimension, display):
    arr = [[0 for i in range(dimension)] for j in range(dimension)]
    xLeft, xRight = click_region[1]-2, click_region[1]+2
    yBottom, yTop = click_region[0]+2, click_region[0]-2
    mines = 0
    valid_locations = []
    for x in range(dimension): 
        for y in range(dimension):
            if x not in range (xLeft,xRight+1) or y not in range (yTop, yBottom+1):
                valid_locations.append([y,x])
    # print(len(valid_locations))
    while mines<mine_number:
        cord = random.randint(0,len(valid_locations)-1)
        arr[valid_locations[cord][0]][valid_locations[cord][1]]=1
        valid_locations.pop(cord)
        mines+=1
    rv = []
    for i in range(len(arr)):
        rv.append([])
        for j in range(len(arr[i])):
            rv[i].append(Tile((i,j),arr[i][j],False,False,rv,display))
    for row in rv:
        for col in row:
            col.updateMineCount()
            # if col.surround_mine>0 and col.getRevealed():
            #     print(col.cords)
    initReveal(rv,click_region)
    return rv

def initReveal(mines, click_region):
    mines[click_region[0]][click_region[1]].setRevealed(True)
    revealHelper(mines,click_region)

#Reveals surrounding tiles as long as they do not touch mine
    #Does so by calling function if not touching mine on surrounding tiles to reveal them
def revealHelper(mines, cord):
    # print(cord)
    if (not mines[cord[0]][cord[1]].flagged): mines[cord[0]][cord[1]].revealed=True
    nearby_mine = False
    nearby_mine_loc = (0,0)
    lowRow, highRow, lowCol, highCol = cord[0]-1, cord[0]+1, cord[1]-1, cord[1]+1
    if lowRow<0: lowRow=0
    if lowCol<0: lowCol=0
    i, j = lowRow, lowCol
    while i<len(mines) and i<=highRow:
        j=lowCol
        while j<len(mines) and j<=highCol:
            if mines[i][j].is_mine:
                nearby_mine = True
                nearby_mine_loc = (i,j)
            j+=1
        i+=1
    if not nearby_mine:
        # print(cord)
        i, j = lowRow, lowCol
        while i<len(mines) and i<=highRow:
            j=lowCol
            while j<len(mines) and j<=highCol:
                if (i,j)!=cord and not mines[i][j].revealed:
                    revealHelper(mines,(i,j))
                j+=1
            i+=1
def generateEmpty(dimension):
    arr=[]
    for i in range(dimension):
        arr.append([])
        for j in range(dimension):
            arr[i].append(Tile((i,j),0,False,False,arr,screeny))
    return arr
def leave():
    py.quit()
    return 0
def leave_menu():
    return False
def stackBypass():
    return True
back = util.Button(10,10,30,30,"Buttons\\Back1.png","Buttons\\Back2.png","Buttons\\Back3.png",screeny,stackBypass)
def runGame():
    py.mixer.music.play(-1,0,100)
    screeny.fill("white")
    py.display.update()
    mines = generateEmpty(20)
    notClicked = True
    flagCount = util.numberHolder(mineCount.number)
    quit = True
    while notClicked:
        if not quit:break
        quit=back.state_update()
        for ev in py.event.get():
            if ev.type == py.QUIT:
                py.quit()
            mouseButton = -1
            if ev.type == py.MOUSEBUTTONDOWN:
                mouseDown = True
                while mouseDown:
                    for evs in py.event.get():
                        if evs.type == py.MOUSEBUTTONUP:
                            mouseDown=False
                            mouseButton = evs.button
                mousePos = py.mouse.get_pos()
                cords = ((mousePos[1]-51)//20,(mousePos[0]-51)//20)
                if mousePos[0]>=50 and mousePos[0]<=450 and mousePos[1]>=50 and mousePos[1]<=450:
                    if mouseButton==1:
                        # print(cords)
                        mines = generateMines(cords,mineCount.number,20,screeny)
                        notClicked=False
                elif mousePos[0]>=10 and mousePos[0]<=40 and mousePos[1]>=10 and mousePos[1]<=40:
                    if mouseButton==1:
                        quit=False
                        break
        py.display.update()
        for i in mines:
            for j in i:
                j.load()    
        screeny.blit(images[-1],(150,450))
        screeny.blit(fonty.render(str(flagCount),False,"Black"),(230,460))   
    game_state=0
    going = True
    clock = py.time.Clock()
    time_text = util.TimeCalc(0)
    timer = 0
    clock.tick()
    while going:
        clock.tick()
        if(clock.get_fps()>=1):
            timer+=1/(clock.get_fps())
            time_text.update(timer//0.01*0.01)
        # print(time_text)
        screeny.fill("white")
        if not quit: break
        quit=back.state_update()
        for i in mines:
            for j in i:
                # if j.getRevealed() == True: print("wow")
                j.load() 
        for ev in py.event.get():
            mouseButton = -1
            if ev.type == py.QUIT:
                py.quit()
            if ev.type == py.MOUSEBUTTONDOWN:
                mouseDown = True
                while mouseDown:
                    for evs in py.event.get():
                        if evs.type == py.MOUSEBUTTONUP:
                            mouseDown=False
                            mouseButton = evs.button
                mousePos = py.mouse.get_pos()
                cords = ((mousePos[1]-51)//20,(mousePos[0]-51)//20)
                if mousePos[0]>=50 and mousePos[0]<=450 and mousePos[1]>=50 and mousePos[1]<=450:
                    if mouseButton == 1 and not mines[cords[0]][cords[1]].flagged:
                        mines[cords[0]][cords[1]].setRevealed(True)
                        if mines[cords[0]][cords[1]].surround_mine==0: revealHelper(mines,cords)
                    if mouseButton == 3: 
                        mineIsFlagged = mines[cords[0]][cords[1]].flagged
                        if mineIsFlagged:
                            mines[cords[0]][cords[1]].flagged = False
                            flagCount.number+=1
                        elif not mineIsFlagged and flagCount.number>0:
                            # print(flagCount)
                            flagCount.number-=1
                            mines[cords[0]][cords[1]].flagged=True
                elif mousePos[0]>=10 and mousePos[0]<=40 and mousePos[1]>=10 and mousePos[1]<=40:
                    if mouseButton==1:
                        quit=False
                        break
        game_state = processScreen(mines)  
        screeny.blit(images[-1],(150,450))
        screeny.blit(fonty.render(str(flagCount),False,"Black"),(230,460))
        screeny.blit(images[-2],(150,530))
        screeny.blit(fonty.render(time_text.__str__(),False,"Black"),(230,540))
        py.display.update()      
        if game_state!=0:
            going = False
    for i in mines:
        for j in i:
            j.load()  
    py.display.update()
    if not quit:
        py.mixer.music.stop()
        screeny.fill("white")
        py.display.update()
        startup()
    elif game_state == -1:
        time.sleep(1)
        endScreen(13)
    elif game_state == 1:
        f = open("storage.json")
        funny = json.load(f)
        for i in funny:
            if funny[i]>time_text.getTime():
                funny[i]=time_text.getTime()
                break
        f.close()
        f2 = open("storage.json","w")
        json.dump(funny,f2)
        f2.close()
        time.sleep(1)
        endScreen(14)

def processScreen(mines):
    mineCount = 0
    flaggedCount = 0
    for i in mines:
        for j in i:
            if j.is_mine and j.getRevealed():
                return -1
            if j.is_mine: mineCount += 1
            if j.is_mine and j.flagged: flaggedCount +=1
    if flaggedCount == mineCount:
        return 1
    return 0

def endScreen(image_number):
    screeny.fill("white")
    screeny.blit(images[image_number],(0,0))
    py.display.update()
    time.sleep(2)
    py.mixer.music.stop()
    startup()

def returner():
    return False
quit_button2 = util.Button(150, 450, 200,100, "Buttons\\Quit_1.png","Buttons\\Quit_2.png","Buttons\\Quit_3.png",screeny, returner)
def optionScreen():
    bar = True
    counter=0
    while bar:
        if (counter==0):
            time.sleep(0.2)
        pos = py.mouse.get_pos()
        pressed = py.mouse.get_pressed(3)[0]
        if pressed and pos[0]>=75 and pos[0]<=425 and pos[1]>=87.5 and pos[1]<=162.5:
            barx.number = (pos[0]-25)
        if pressed and pos[0]>=75 and pos[0]<=425 and pos[1]>=287.5 and pos[1]<=362.5:
            barx2.number = (pos[0]-25)
        screeny.fill("white")
        for ev in py.event.get():
            if ev.type == py.QUIT:
                py.event.clear()
                py.quit()
        screeny.blit(barImages[1],(75,100))
        screeny.blit(barImages[0],(barx.number,87.5))
        screeny.blit(barImages[1],(75,300))
        screeny.blit(barImages[0],(barx2.number,287.5))
        mineCount.number = 10+barx.number//2
        volume.number = (barx2.number/350)-0.14
        py.mixer.music.set_volume(volume.number)
        minezy = fonty.render("Mines: "+str(mineCount.number),False,"black")
        minezy2 = fonty.render("Volume: "+str(int(volume.number*100))+"%",False,"black")
        screeny.blit(minezy,(175,50))
        screeny.blit(minezy2,(175,250))
        bar = quit_button2.state_update()
        py.display.update()
        counter+=1
    startup()
    

start_button = util.Button(150,200,200,100,"Buttons\\Start_1.png","Buttons\\Start_2.png","Buttons\\Start_3.png",screeny,runGame)
quit_button = util.Button(150, 450, 200, 100, "Buttons\\Quit_1.png","Buttons\\Quit_2.png","Buttons\\Quit_3.png",screeny, leave)
options_button = util.Button(150, 325, 200, 100, "Buttons\\Options_1.png","Buttons\\Options_2.png","Buttons\\Options_3.png",screeny, optionScreen) 

bomb_banner = util.Background("Backgrounds\\Bombs.png",screeny)
def startup():
    tv = True
    counter=0
    screeny.fill("white")
    while tv:
        if counter==0:
            time.sleep(0.2)
        for ev in py.event.get():
            if ev.type == py.QUIT:
                py.quit()
            bomb_banner.insert()
            tv = start_button.state_update()
            quit_button.state_update()
            options_button.state_update()
        counter+=1
    py.display.update()
# startup()
# py.quit()

def AIGameplay(tileBias=0, flagChance = 25, mineCount=40):
    py.init()
    py.font.init()
    images = [py.image.load("Minesweeper\\1.png"),py.image.load("Minesweeper\\2.png"),py.image.load("Minesweeper\\3.png"),py.image.load("Minesweeper\\4.png"),
              py.image.load("Minesweeper\\5.png"),py.image.load("Minesweeper\\6.png"),py.image.load("Minesweeper\\7.png"),py.image.load("Minesweeper\\8.png"),
              py.image.load("Minesweeper\\pressedTile.png"),py.image.load("Minesweeper\\tile.png"),py.image.load("Minesweeper\\Flag.png"),py.image.load("Minesweeper\\mine.png"),
              py.image.load("Minesweeper\\Boom.png"),py.image.load("Minesweeper\\Loss Screen.png"),py.image.load("Minesweeper\\winscreen.png"),py.image.load("Minesweeper\\Stopwatch.png"),py.image.load("Minesweeper\\BigFlag.png")]
    fonty = py.font.SysFont('comicsansms',24)
    screen = py.display.set_mode((500,600))
    screen.fill("white")
    py.display.update()
    flagCount = mineCount
    mines = generateEmpty(20)
    screen.blit(images[-1],(150,450))
    screen.blit(fonty.render(str(flagCount),False,"Black"),(230,460))   
    # cords = (random.randint(0,len(mines)-1),random.randint(0,len(mines)-1))
    cords = [19,0]
    mines = generateMines(cords,mineCount,20,screen)
    game_state=0
    going = True
    clock = py.time.Clock()
    time_text = util.TimeCalc(0)
    timer = 0
    clock.tick()
    counter = 0
    py.display.update()
    while going:
        # time.sleep(0.1)
        clock.tick()
        if(clock.get_fps()>=1):
            timer+=1/(clock.get_fps())
            time_text.update(timer//0.01*0.01)
        # print(time_text)
        screeny.fill("white")
        for i in mines:
            for j in i:
                # if j.getRevealed() == True: print("wow")
                j.load() 
        for ev in py.event.get():
            if ev.type == py.QUIT:
                py.quit()
        if counter%2==0:
            weight_list = []
            for i in range(len(mines)):
                for j in range(len(mines[0])):
                    revealCount = 0
                    min_i, min_j = i-1, j-1
                    max_i, max_j = i+1, j+1
                    if min_i<0: min_i=0
                    if min_j<0: min_j=0
                    if max_i>19:max_i=19
                    if max_j>19:max_j=19
                    if not mines[i][j].revealed and not mines[i][j].flagged:
                        for row in range(min_i,max_i+1):
                            for col in range(min_j,max_j+1):
                                if mines[row][col].revealed:
                                    revealCount+=1 
                                    weight_list.append((abs(mines[row][col].surround_mine-tileBias),[i,j]))
            # print(weight_list,"\n\n\n\n\n")
            if revealCount>=4:
                mines[i][j].flagged=True
                flagCount-=1
            elif len(weight_list)>0:
                min, mindex = 20, -1
                for item in range(len(weight_list)):
                    if weight_list[item][0]<min: 
                        min, mindex = weight_list[item][0], item
                chance = random.randint(1,100)
                if chance>flagChance or flagCount==0: mines[weight_list[mindex][1][0]][weight_list[mindex][1][1]].revealed = True
                else: 
                    mines[weight_list[mindex][1][0]][weight_list[mindex][1][1]].flagged = True
                    flagCount-=1    
        game_state = processScreen(mines)  
        screeny.blit(images[-1],(150,450))
        screeny.blit(fonty.render(str(flagCount),False,"Black"),(230,460))
        screeny.blit(images[-2],(150,530))
        screeny.blit(fonty.render(time_text.__str__(),False,"Black"),(230,540))
        py.display.update()      
        if game_state!=0:
            going = False
    for i in mines:
        for j in i:
            j.load()  
    py.display.update()
    if game_state == -1:
        return scorer(mines)
    elif game_state == 1:
        f = open("storage.json")
        funny = json.load(f)
        for i in funny:
            if funny[i]>time_text.getTime():
                funny[i]=time_text.getTime()
                break
        f.close()
        f2 = open("storage.json","w")
        json.dump(funny,f2)
        f2.close()
        return scorer(mines)
        
def scorer(mines):
    rv = [0,0]
    for row in mines:
        for tile in row:
           if tile.revealed and not tile.is_mine: rv[0]+=1
           elif tile.flagged and not tile.is_mine: rv[1]+=1 
    return rv
AIGameplay()