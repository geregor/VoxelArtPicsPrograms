import DiamondSquare as DS
import numpy as np
import seaborn
from time import sleep
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter

def show_terrain_2D(terrain_array):

    seaborn.set()
    ax = seaborn.heatmap(terrain_array)

#make a height map of size 16x20, with values ranging from 1 to 100, with moderate roughness
heights = DS.diamond_square(shape=(256,256),
                         min_height=1,
                         max_height=100,
                         roughness=0.25)
show_terrain_2D(heights)
print("Карта высот создана!")
n = 256
map = np.zeros((n,100,n), dtype='B')

def create_map ():
    for x in range(len(heights)): #Берем линию из высот
        for z in range(len(heights[x])): #Берем точку из линии высот
            for i in range(int(heights[x][z])): #Берем все возможные числа при этой высоте
                map[x][99-i][z] = 1

print("Создание карты с помощью высот")
create_map()
sleep(5)
vox = Vox.from_dense(map)
print("Рендер карты")
VoxWriter('test.vox', vox).write()
print("Карта text.vox создана")