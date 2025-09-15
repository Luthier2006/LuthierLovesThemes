import math
from turtle import *
import colorsys as cs

tracer(10)
bgcolor('black')
h = 0.8

def hearth(k):
    return 15*math.sin(k)**3
def line(k):
    return 12*math.cos(k)-5*\
    math.cos(2*k)-2*\
    math.cos(3*k)-\
    math.cos(4*k)
for i in range(2000):
    goto(hearth(i)*20, line(i)*20)
    for j in range(5):
        c = cs.hsv_to_rgb(h,j/5,1)
        color('red')
    goto(0, 0)
    
done()