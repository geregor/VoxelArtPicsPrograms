from MidpointDisplacement import midpoint_displacement
import DiamondSquare as DS
import numpy as np
import seaborn
from time import sleep
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import random
from palette.pal import palala
import time
#make a height map of size 16x20, with values ranging from 1 to 100, with moderate roughness
n = 256
HEIGHT = 120
now = time.time()
heights = DS.diamond_square(shape=(n,n),
                         min_height=1,
                         max_height=HEIGHT,
                         roughness=0.32)
map = np.zeros((n,HEIGHT,n), dtype='B')
lands_one = np.zeros((n,n), dtype='B')
print(f"Время на создание карты высот: {time.time()-now} секунд")
onow = time.time()

def create_map ():
    now = time.time()
    for x in range(len(heights)): #Берем линию из высот
        for z in range(len(heights[x])): #Берем точку из линии высот
            if 60 <= int(heights[x][z]) < 80:
                lands_one[x][z] = int(heights[x][z])
            for i in range(int(heights[x][z])): #Берем все возможные числа при этой высоте
                #if (0 <= i <= 15):
                 #   map[x][-i-1][z] = 1
                #if (15 < i < 55):
                 #   map[x][-i-1][z] = 2
                if (i > 80):
                    map [ x ] [ -i - 1 ] [ z ] = 3
                elif (55 <= i < 58):
                    map [ x ] [ -i - 1 ] [ z ] = 4
                else:
                    map [x][-i-1][z] = 5
            if i < 54:
                for k in range( 55 ) :
                    if map [ x ] [ -k - 1 ] [ z ] == 0 :
                        map [ x ] [ -k - 1 ] [ z ] = 6
    #Чистим чистим
    for i in range(n):
        h = -56
        #print(i)
        jsonmass = [
            {"1": [0,0,0],"2": [i, i+1, i-1]},
            {"1": [n-1,n-1,n-1],"2": [i, i+1, i-1]},
            {"1": [i, i+1, i-1],"2": [0,0,0]},
            {"1": [i, i+1, i-1],"2": [n-1, n-1, n-1],}
        ]
        jsonmass = np.array(jsonmass)
        for k in range(4):
            f = jsonmass[k]['1']
            s = jsonmass[k]['2']
            ma45 = [4,5]
            if i in [0,255] and map[f[0]][h-3][s[0]] == 5:
                map[f[0]][h][s[0]]=5
                map[f[0]][h-1][s[0]]=5
                map[f[0]][h-2][s[0]]=5
            elif map[f[0]][h][s[0]]==4 and (map [f[0]][h-1][s[0]] in ma45 and map [f[1]][h-1][s[1]] in ma45 and map [f[2]][h-1][s[2]] in ma45 ):
                map [f[0]][h][s[0]]=5
                if map[f[0]][h-1][s[0]]==4 and (map [f[0]][h-2][s[0]] in ma45 and map [f[1]][h-2][s[1]] in ma45 and map [f[2]][h-2][s[2]] in ma45 ):
                    map[f[0]][h-1][s[0]]=5
                    if map[f[0]][h-3][s[0]] == 5:
                        map[f[0]][h-2][s[0]] = 5
    print(f"Время на создание карты: {time.time()-now} секунд")

lands_two = np.zeros((int(n/5),int(n/5)), dtype='B')
def sort_decorations ():
    now = time.time()
    for x in range(len(lands_two)):
        for y in range(len(lands_two[x])):
            realcords=[x+random.randint(0,4),y+random.randint(0,4)]
            count = random.randint(0,2)
            lands_two[x][y] = lands_one[x*5][y*5]
    create_decorations()
    print(f"Время на добавление декораций: {time.time()-now} секунд")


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
                            for i in range(3):
                                map[X][height-i][Z]=7
                            for i in range(2):
                                map[X][height-3][Z-i]=7
                                map[X-1][height-3][Z-i]=8
                                map[X+1][height-3][Z-i]=8
                                map[X-2][height-3][Z-i]=8
                                map[X+2][height-3][Z-i]=8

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

land = np.zeros((n,n),dtype='B')
def soft_seas():
    now = time.time()
    for x in range(n):
        for z in range(n):
            if map[x][-56][z] == 0:
                map[x][-55][z] = 6
                land[x][z]=1
    print(f"Время на улучшение моря: {time.time()-now} секунд")

def create_wall (HEIGHT, rougnes, first_point=None, second_point=None, num=1) :
    if num == 1:
        c = 20
    elif num == 2:
        c = 65
    if first_point == second_point and first_point == None:
        first_point, second_point = random.randint(0, c), random.randint(0, c)
    firstXY, secondXY = [0,first_point], [n,second_point]
    result =  midpoint_displacement(firstXY, secondXY, rougnes,1, 8)
    mass=[]
    for i in result:
        mass.append(int(i[1]))
    mass = np.array(mass)
    return mass, [first_point,second_point]

def create_walls ():
    now = time.time()
    roug = 0.5

    for i in range(2):
        pixel=1
        onearray=[4,6]
        maxp=15
        heits1,points1=create_wall(HEIGHT,roug,num=1+i)
        heits2,points2=create_wall(HEIGHT,roug,num=1+i)
        heits3,p=create_wall(HEIGHT,roug, points1[0],points2[0],num=1+i)
        heits4,p=create_wall(HEIGHT,roug, points1[1],points2[1],num=1+i)
        if i == 1:
            pixel = 2
            onearray=[6,1,0,4]
            maxp = 10

        for i in range(n):  #Проходимся по каждой из высот
            for l in range(heits1[i]):  #Выбираем 1 -> ... высоты которая по индексом i
                if map[0][-l-1][i] not in onearray:
                    map[0][-l-1][i]=pixel
            for l in range(heits2[i]): #Выбираем 1 -> ... высоты которая по индексом i
                if map[n-1][-l-1][i] not in onearray:
                    map[n-1][-l-1][i]=pixel
            for l in range(heits3[i]): #Выбираем 1 -> ... высоты которая по индексом i
                if map[i][-l-1][0] not in onearray:
                    map[i][-l-1][0]=pixel
            for l in range(heits4[i]): #Выбираем 1 -> ... высоты которая по индексом i
                if map[i][-l-1][n-1] not in onearray:
                        map[i][-l-1][n-1]=pixel
    print(f"Время на создание стен: {time.time()-now} секунд")

if __name__ == "__main__":
    create_map()
    soft_seas()
    sort_decorations()
    create_walls()
    now=time.time()
    vox = Vox.from_dense(map)
    vox.palette = palala()
    VoxWriter('test.vox', vox).write()
    print(f"Время на форматирования в VOX: {time.time()-now} секунд")
    print(f"Общее время ремя на работу: {time.time()-onow} секунд")