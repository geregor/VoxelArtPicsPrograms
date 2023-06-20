import DiamondSquare as DS
import numpy as np
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import random
#make a height map of size 16x20, with values ranging from 1 to 100, with moderate roughness
n = 256
HEIGHT = 120
heights = DS.diamond_square(shape=(n,n),
                         min_height=1,
                         max_height=HEIGHT,
                         roughness=0.32)

print("Карта высот создана!")
map = np.zeros((n,HEIGHT,n), dtype='B')
lands_one = np.zeros((n,n), dtype='B')

def create_map ():
    for x in range(len(heights)): #Берем линию из высот
        for z in range(len(heights[x])): #Берем точку из линии высот
            if 60 <= int(heights[x][z]) < 80:
                lands_one[x][z] = int(heights[x][z])
            for i in range(int(heights[x][z])): #Берем все возможные числа при этой высоте
                if (0 <= i <= 15):
                    map[x][-i-1][z] = 1
                elif (15 < i < 55):
                    map[x][-i-1][z] = 2
                elif (i > 80):
                    map [ x ] [ -i - 1 ] [ z ] = 3
                elif (55 <= i < 58):
                    map [ x ] [ -i - 1 ] [ z ] = 4
                else:
                    map [x][-i-1][z] = 5
            if i < 54:
                for k in range( 55 ) :
                    if map [ x ] [ -k - 1 ] [ z ] == 0 :
                        map [ x ] [ -k - 1 ] [ z ] = 6

lands_two = np.zeros((int(n/5),int(n/5)), dtype='B')
def sort_decorations ():
    for x in range(len(lands_two)):
        for y in range(len(lands_two[x])):
            realcords=[x+random.randint(0,4),y+random.randint(0,4)]
            count = random.randint(0,2)
            lands_two[x][y] = lands_one[x*5][y*5]


def create_decorations ():
    for x in range(len(lands_two)):
        for z in range(len(lands_two[x])):
            if lands_two[x][z] != 0:
                X = x*5
                Z = z*5
                count = random.randint(0,2)
                if count == 0:
                    randx = random.randint(0,2)
                    randz = random.randint( 0 , 2 )
                    X = X + randx
                    Z = Z + randz
                    height=HEIGHT-int(heights[X][Z])-1
                    if 5 <= X <= n-5 and 5 <= Z <= n-5:
                        try:
                            map[X][height][Z]=7

                            map[X][height-1][Z]=7

                            map[X][height-2][Z]=7

                            map[X][height-3][Z]=7
                            map[X-1][height-3][Z]=8
                            map[X+1][height-3][Z]=8
                            map[X-2][height-3][Z]=8
                            map[X+2][height-3][Z]=8

                            map[X][height-3][Z-1]=8
                            map[X-1][height-3][Z-1]=8
                            map[X+1][height-3][Z-1]=8
                            map[X-2][height-3][Z-1]=8
                            map[X+2][height-3][Z-1]=8

                            map[X][height-3][Z-2]=8
                            map[X-1][height-3][Z-2]=8
                            map[X+1][height-3][Z-2]=8
                            map[X+2][height-3][Z-2]=8

                            map[X][height-3][Z+1]=8
                            map[X-1][height-3][Z+1]=8
                            map[X+1][height-3][Z+1]=8
                            map[X-2][height-3][Z+1]=8
                            map[X+2][height-3][Z+1]=8

                            map[X][height-3][Z+2]=8
                            map[X-1][height-3][Z+2]=8
                            map[X+1][height-3][Z+2]=8
                            map[X-2][height-3][Z+2]=8

                            map[X][height-4][Z]=8
                            map[X-1][height-4][Z]=8
                            map[X+1][height-4][Z]=8
                            map[X][height-4][Z-1]=8
                            map[X][height-4][Z+1]=8

                            map[X][height-5][Z]=8
                        except:
                            return 0

def soft_seas():
    for x in range(n):
        for z in range(n):
            if map[x][-56][z] == 0:
                map[x][-55][z] = 6

print("Создание карты с помощью высот")
create_map()

print("Создание берегов")
soft_seas()
print("Добавление декораций")
sort_decorations()
create_decorations()
vox = Vox.from_dense(map)

print("Рендер карты")
#pal = [ Color(150,250,30,255)] + [Color(140,100,30,255)] + [Color(30,0,90,255)]                                                                                      6
pal = [ Color(74, 57, 32, 255) ] + [  Color(84, 91, 49, 255) ]  + [  Color(255, 255, 255, 255) ] + [  Color(187, 201, 0, 255) ] + [  Color(70, 120, 41, 255) ] + [ Color( 0, 0, 255, 255)]+ [Color(255, 114, 0, 255)] + [Color(30, 128, 17, 255)]
vox.palette = pal
VoxWriter('test.vox', vox).write()
print("Карта text.vox создана")