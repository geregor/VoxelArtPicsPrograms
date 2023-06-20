import numpy as np
import random
import math
from matplotlib.cm import inferno

from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter

n = 220 # < 245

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

for i in range(int(math.sqrt(n*1.75))): #1.5 ... 2.5
    make_a_flat()

print("Создание карты с помощью высот")
create_map()

a = np.array(
    array
)

pal = [ random.randint(0,255),random.randint(0,255),random.randint(0,255),random.randint(0,255)]
#print(pal)
vox = Vox.from_dense(map)
#vox.palette = pal
print("Рендер карты")
VoxWriter('test.vox', vox).write()
print("Карта text.vox создана")