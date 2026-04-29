import pygame as py
import Utilities as util
import time
py.init()

def leave():
    py.quit()
    return 0
screen_1 = True
def leave_menu():
    return False
screeny = py.display.set_mode((500,600))
start_button = util.Button(150,200,200,100,"Buttons\\Start_1.png","Buttons\\Start_2.png","Buttons\\Start_3.png",screeny,leave_menu)
quit_button = util.Button(150, 450, 200, 100, "Buttons\\Quit_1.png","Buttons\\Quit_2.png","Buttons\\Quit_3.png",screeny, leave) 
opening_banner = util.Background("Backgrounds\\Banner.png",screeny)
screeny.fill("white")
while screen_1:
    screen_1=start_button.state_update()
    quit_button.state_update()
    opening_banner.insert()
    for ev in py.event.get():
        opening_banner.insert()
        if ev.type == py.QUIT:
            py.quit()
            opening_banner.insert()
        screen_1=start_button.state_update()
        quit_button.state_update()
util.trans_out(screeny,10)

screen_2 = True
mine_button = util.Button(50,200,150,150,"Buttons\\Mine_1.png","Buttons\\Mine_2.png","Buttons\\Mine_3.png",screeny,None)
jump_button = util.Button(300, 200, 150, 150, "Buttons\\Jump_1.png","Buttons\\Jump_2.png","Buttons\\Jump_3.png", screeny, None)
pac_button = util.Button(175,375,150,150, "Buttons\\Pac_1.png","Buttons\\Pac_2.png","Buttons\\Pac_3.png",screeny, None)
game_select = util.Background("Backgrounds\\Game_Selection.png",screeny)
for i in range(0,10,1):
    screeny.fill("white")
    game_select.insert()
    mine_button.state_update()
    jump_button.state_update()
    pac_button.state_update()
    screeny.fill("black", (0,0,500,screeny.get_height()-screeny.get_height()/10*(i+1)))
    py.display.update()
    time.sleep(.1)
py.event.clear()
screeny.fill("white")
counter=0
while screen_2:
    game_select.insert()
    mine_button.state_update()
    jump_button.state_update()
    pac_button.state_update()
    if counter==0:time.sleep(0.2)
    for ev in py.event.get():
        if ev.type == py.QUIT:
            py.quit()
        game_select.insert()
        mine_button.state_update()
        jump_button.state_update()
        pac_button.state_update()
        counter+=1
py.quit()