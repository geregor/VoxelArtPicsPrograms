from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import numpy as np
import random, time, math


const = 0.25
N = 5
#Заполнение массива рандомно 20% - пусто, 40% - закрашено 1, 40% - закрашено 2
def create_rude(const=0.25,N=5):
	mass=np.array([[[
		1 if random.randint(1,10) in [2,3] else 0 for X in range(N)
	] for Y in range(N)
	] for Z in range(N)
	])
	# for X in range(len(mass)):
	# 	for Y in range(len(mass)):
	# 		for Z in range(len(mass)):
	# 			rint = random.randint(1,10)
	# 			if 1 < rint < 4:
	# 				mass[X][Y][Z] = 1
	NN=N-1
	#print(mass)
#Отфильтровываем на сегменты
#for i in range(27):
#	print(f"{(i // 3) // 3} - {(i // 3) % 3} - {i % 3} - {i}")


	for i in range(25):
		nowtime=time.time()
		for randX in range(N):
			for randY in range(N):
				for randZ in range(N):
					count=0
					kount=0
					#print(randX,randY,randZ)
					col=mass[randX][randY][randZ]
					for i in range(3**3):
						x1 = ((i//3)//3)-1
						y1 = ((i//3)%3)-1
						z1 = (i%3)-1
						if not x1==y1==z1==0:
							kount += 1
							try:
								if mass[randX+x1][randY+y1][randZ+z1] == col:
									count += 1
							except:
								pass

					if count/kount<const:
						mass[randX][randY][randZ]=0
						while True:
							getX=random.randint(0,NN)
							getY=random.randint(0,NN)
							getZ=random.randint(0,NN)
							if mass[getX][getY][getZ]==0:
								mass[getX][getY][getZ]=col
								break
	return mass

	print(f"{time.time()-nowtime} seconds")



#Палитра

pal = [Color(255, 153, 0, 255),Color(51, 0, 255, 255)]

#Рендер

# vox=Vox.from_dense(mass)
# vox.palette=pal
# VoxWriter('test.vox',vox).write()
