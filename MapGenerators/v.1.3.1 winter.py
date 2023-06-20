from MidpointDisplacement import midpoint_displacement
import DiamondSquare as DS
import numpy as np
from time import sleep
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import random
from palette.pal import palala
import time
from materials import *
import math

#make a height map of size 16x20, with values ranging from 1 to 100, with moderate roughness
n = 256
HEIGHT = 120
now = time.time()
heights = DS.diamond_square(shape=(n,n),
                         min_height=1,
                         max_height=HEIGHT,
                         roughness=0.33)
heights = np.array(heights)
map = np.zeros((n,HEIGHT,n), dtype='B')
lands_one = np.zeros((n,n), dtype='B')
print(f"Время на создание карты высот: {time.time()-now} секунд")
onow = time.time()

def create_map ():
    now = time.time()
    for x in range(len(heights)): #Берем линию из высот
        for z in range(len(heights[x])): #Берем точку из линии высот
            if 60 <= int(heights[x][z]) < 87:
                lands_one[x][z] = int(heights[x][z])
            for i in range(int(heights[x][z])): #Берем все возможные числа при этой высоте
                if i+1 == int(heights[x][z]):
                    if i > 55:
                        map[x][-i-1][z] = 3
                else:
                    map [x][-i-1][z] = 5
            if i < 55:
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
    print(f"Время на добавление декораций 1: {time.time()-now} секунд")



def create_decorations ():
    now=time.time()
    for x in range(len(lands_two)):
        for z in range(len(lands_two[x])):
            if lands_two[x][z] != 0:
                count = random.randint(0,100)
                randx=random.randint(0,2)
                randz=random.randint(0,2)
                X=x*5+randx
                Z=z*5+randz
                height=HEIGHT-int(heights[X][Z])-1
                if count <= 45 and 5<=X<=n-5 and 5<=Z<=n-5:
                    tree = trees[random.randint(0,2)]
                    for index,t in enumerate(tree):
                        for cord in t:
                            map[X+cord[0]][height-index+1][Z+cord[1]]=cord[2]

                elif 90 < count < 97 and 5<=X<=n-5 and 5<=Z<=n-5:
                    randomnum = random.randint(0,2)
                    material=random_details[randomnum][random.randint(0, len(random_details[randomnum])-1)]
                    try:
                        for index,t in enumerate(material):
                            for cord in t:
                                map[X+cord[0]][height-index+1][Z+cord[1]]=cord[2]
                    except Exception as err:
                        print(err)
                elif count >= 99 and 5<=X<=n-5 and 5<=Z<=n-5:
                    material=random_material[random.randint(0,1)]
                    try:
                        for index,t in enumerate(material):
                            for cord in t:
                                map[X+cord[0]][height-index+1][Z+cord[1]]=cord[2]
                    except Exception as err:
                        print(err)
    print(f"Время на добавление декораций 2: {time.time()-now} секунд")

#land = np.zeros((n,n),dtype='B')
def soft_seas():
    now = time.time()
    for x in range(n):
        for z in range(n):
            if map[x][-56][z] == 0:
                map[x][-55][z] = 9
                #land[x][z]=1
    print(f"Время на улучшение моря: {time.time()-now} секунд")

def create_wall (rougnes, first_point=None, second_point=None, num=1) :
    if num == 1:
        c = [0, 20]
    elif num == 2:
        c = [0, 65]
    elif num == 3:
        c = [52, 69]
    if first_point == second_point and first_point == None:
        first_point, second_point = random.randint(c[0], c[1]), random.randint(c[0], c[1])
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
    c = True
    for i in range(3):
        pixel=1
        onearray=[4,6]
        maxp=15
        heits1,points1=create_wall(roug,num=1+i)
        heits2,points2=create_wall(roug,num=1+i)
        heits3,p=create_wall(roug, points1[0],points2[0],num=1+i)
        heits4,p=create_wall(roug, points1[1],points2[1],num=1+i)
        if i == 1:
            pixel = 2
            onearray=[6,1,0,4,9]
            maxp = 10
        elif i == 2:
            onearray=[3, 6, 0, 2, 1, 9]
            pixel = 10
            c = False

        for i in range(n):  #Проходимся по каждой из высот

            for l in range(heits1[i]):  #Выбираем 1 -> ... высоты которая по индексом i
                if map[0][-l-1][i] not in onearray :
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

def make_a_flat (mass):
    for x in range( n ) :
        for z in range( n ) :
            massiv = []
            if (x > 0):
                if (0 < z < n-1) :
                    massiv.append( mass [ x - 1 ] [ z - 1 ] )
                if (0 < z < n-1):
                    massiv.append( mass [ x - 1 ] [ z + 1 ] )
                massiv.append(mass[ x-1 ] [ z ])
            if (0 < z < n-1):
                massiv.append(mass[ x ] [ z-1 ])
            if (0 < z < n-1):
                massiv.append(mass[ x ] [ z+1 ])
            if (x < n-1):
                if (0 < z < n-1):
                    massiv.append(mass[ x+1 ] [ z-1 ])
                if (0 < z < n-1):
                    massiv.append(mass[ x+1 ] [ z+1 ])
                massiv.append(mass[ x+1 ] [ z ])

            around = int(sum(massiv)/len(massiv))
            mass [ x ] [ z ] = around
    return mass

def create_ices():
    icesmass = []
    for x in range(n):
        for y in range(n):
            if map[x][-55][y] == 9:
                icesmass.append([x,y])

    percent = 1
    for data in icesmass:
        if random.randint(0,200) < percent:
            Nrange = random.randint(0,3)
            Nheight = random.randint(2,8)
            for i in range(Nheight):
                for X in range(-7,7):
                    for Y in range(-7,7):
                        if int( ( math.fabs(X) + math.fabs(Y) )/2 ) < Nrange and data[0]+X < 256 and data[1]+Y < 256 and map[data[0]+X][-55-i][data[1]+Y] not in [10, 5, 2]:
                            chance = random.randint(0, Nheight-i)
                            if i == 0:
                                map[data[0]+X][-55-i][data[1]+Y] = 9
                            elif chance > 1 and map[data[0]+X][-54-i][data[1]+Y] == 9:
                                map[data[0]+X][-55-i][data[1]+Y] = 9
                        elif i == 0 and Nrange != 0 and int( ( math.fabs(X) + math.fabs(Y) )/2 ) < 5:
                            chance = random.randint(0,10)
                            if data[0]+X < 256 and data[1]+Y < 256 and chance < 6 and map[data[0]+X][-55][data[1]+Y] not in [10, 5, 2]:
                                map[data[0]+X][-55][data[1]+Y] = 6


    Nheights = np.zeros((n,n), dtype='B')
    for X in range(n):
        for Y in range(n):
            for H in range(HEIGHT):
                if map[X][-H][Y] == 9 and map[X][-H-1][Y] == 0 and H != 55:
                    Nheights[X][Y] = H
    for i in range(2):
        Nheights = make_a_flat(Nheights)

    for X in range(len(Nheights)):  #Берем линию из высот
        for Y in range(len(Nheights[X])):  #Берем точку из линии высот
            for H in range(Nheights[X][Y]):  #Берем все возможные числа при этой высоте
                map[X][-55-H][Y]=9




if __name__ == "__main__":
    create_map()
    soft_seas()
    sort_decorations()
    create_walls()
    create_ices()

    now=time.time()
    vox = Vox.from_dense(map)
    vox.palette = palala()
    VoxWriter('test.vox', vox).write()
    print(f"Время на форматирования в VOX: {time.time()-now} секунд")
    print(f"Общее время ремя на работу: {time.time()-onow} секунд")