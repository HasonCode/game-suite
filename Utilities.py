import pygame as py
import time
class Button:
    def __init__(self, x, y, x_size, y_size, img_1, img_2, img_3, display, function):
        self.x=x
        self.y=y
        self.x_size = x_size
        self.y_size = y_size
        self.images = [py.image.load(img_1),py.image.load(img_2),py.image.load(img_3)]
        self.display = display
        self.function = function
    def but_blit(self,state):
        self.display.blit(self.images[state],(self.x,self.y))
        # py.display.update()
    def state_update(self):
            cords = py.mouse.get_pos()
            down = py.mouse.get_pressed()[0]
            hovering = cords[0]>=self.x and cords[0]<=self.x+self.x_size and cords[1]>=self.y and cords[1]<=self.y+self.y_size
            if hovering and down:
                self.but_blit(2)
                return self.process()
            elif hovering:
                self.but_blit(1)
                return True
            else:
                self.but_blit(0)
                return True
    def process(self):
        return self.function()

class Background:
    def __init__(self,image,display):
        self.image = py.image.load(image)
        self.display=display
    def insert(self):
        self.display.blit(self.image,(0,0))
        py.display.update()

def trans_out(display,breaks):
    for i in range(breaks):
        display.fill("black",(0,0,display.get_width(),display.get_height()/breaks*(i+1)))
        py.display.update()
        time.sleep(1/breaks)
class numberHolder:
    def __init__(self, number):
        self.number = number
    def __str__(self):
        return str(self.number)
class TimeCalc:
    def __init__(self, time):
        self.time = time
    def __str__(self):
        hour = self.time//360
        minute = self.time%360//60
        second = self.time//1%60
        milli = self.time-self.time//1
        return str(int(hour))+":"+str(int(minute))+":"+str(int(second))+":"+str(int(milli*100))
    def update(self,time):
        self.time = time
    def getTime(self):
        return self.time
        
