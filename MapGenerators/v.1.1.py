import numpy as np
import random

from matplotlib.cm import inferno

from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter

n = 100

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
            #print(heights[x][z])

def make_a_flat ():
    for x in range( n ) :
        for z in range( n ) :
            massiv = []
            if (x > 0):
                if (0 < z < n-1) :
                    massiv.append( heights [ x - 1 ] [ z - 1 ] )
                if (0 < z < n-1):
                    massiv.append( heights [ x - 1 ] [ z + 1 ] )
                massiv.append(heights[ x-1 ] [ z ])
            if (0 < z < n-1):
                massiv.append(heights[ x ] [ z-1 ])
            if (0 < z < n-1):
                massiv.append(heights[ x ] [ z+1 ])
            if (x < n-1):
                if (0 < z < n-1):
                    massiv.append(heights[ x+1 ] [ z-1 ])
                if (0 < z < n-1):
                    massiv.append(heights[ x+1 ] [ z+1 ])
                massiv.append(heights[ x+1 ] [ z ])

            around = int(sum(massiv)/len(massiv))
            heights [ x ] [ z ] = around
print("Создание высот")
create_heights()
print("Выравнивание высот")

for i in range(int(n*0.13)):
    make_a_flat()
print("Создание карты с помощью высот")
create_map()

a = np.array(
    array
)

pal = [ Color(random.randint(0,255),random.randint(0,255),random.randint(0,255),random.randint(0,255)) ]

vox = Vox.from_dense(map)
vox.palette = pal
print("Рендер карты")
VoxWriter('test.vox', vox).write()
print("Карта text.vox создана")