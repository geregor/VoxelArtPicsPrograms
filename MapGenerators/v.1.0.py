import numpy as np
import random

from matplotlib.cm import inferno

from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter

n = 256

map = np.zeros((n,n,n), dtype='B')
heights = np.zeros((n,n), dtype='B')

array = []

def create_map ():
    for x in range(len(heights)): #Берем линию из высот
        for z in range(len(heights[x])): #Берем точку из линии высот
            for i in range(heights[x][z]): #Берем все возможные числа при этой высоте
                map[x][i][z] = 1

def create_heights ():
    for x in range(n):
        for z in range(n):
            heights[x][z] = random.randint(0,n)
            print(heights[x][z])

def make_a_flat ():
    for x in range( n ) :
        for z in range( n ) :

            start = heights [ x ] [ z ]
            end =  (start + heights [ x ] [ z-1 ])/2
            if (end > start):
                heights [ x ] [ z ] = random.randint( start , int(end) )
            elif (start > end):
                heights [ x ] [ z ] = random.randint( int(end) , start )
            else:
                heights [ x ] [ z ] = random.randint( 0, int( end ))

create_heights()

for i in range(int(n*0.17)):
    make_a_flat()



create_map()


for i in heights:
    print(i)





a = np.array(
    array
)

pal = [ Color(random.randint(0,255),random.randint(0,255),random.randint(0,255),random.randint(0,255)) ]

vox = Vox.from_dense(map)
vox.palette = pal

VoxWriter('test.vox', vox).write()