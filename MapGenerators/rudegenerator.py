from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import numpy as np
import random
import time

N = 255
HEIGHT = 120
const = 0.25
map = np.zeros((N,HEIGHT,N), dtype=object)
now = time.time()
K = 0
KK = 0
for x in range(int(N/5)):
	for y in range(int(HEIGHT/5)):
		for z in range(int(N/5)):
			if random.randint(0,45) == 1 and ((x==0 or x==int(N/5)-1) or (z==0 or z==int(N/5)-1)):
				X,Y,Z = x*5,y*5,z*5
				print(x,y,z)
				# mass=np.zeros((5,5,5),dtype='B')
				for X0 in range(5):
					for Y0 in range(5):
						for Z0 in range(5):
							rint=random.randint(1,10)
							if 1<rint<4:
								map[X+X0][Y+Y0][Z+Z0]=1

				for i in range(25):
					nowtime=time.time()
					for randX in range(5):
						for randY in range(5):
							for randZ in range(5):
								count=0
								kount=0
								col=map[X+randX][Y+randY][Z+randZ]
								for i in range(3**3):
									x1=((i//3)//3)-1
									y1=((i//3)%3)-1
									z1=(i%3)-1
									if not x1==y1==z1==0:
										kount+=1
										try:
											if map[X+randX+x1][Y+randY+y1][Z+randZ+z1]==col:
												count+=1
										except:
											pass

								K+=1
								KK+= count/kount
								if count/kount<const:
									map[X+randX][Y+randY][Z+randZ]=0
									while True:
										getX=random.randint(0,4)
										getY=random.randint(0,4)
										getZ=random.randint(0,4)
										if map[X+getX][Y+getY][Z+getZ]==0:
											map[X+getX][Y+getY][Z+getZ]=col
											break

						# for randX in range(5):
						# 	for randY in range(5):
						# 		for randZ in range(5):
						# 			if mass[randX][randY][randZ] == 1:
						# 				try:
						# 					map[X+randX][Y+randY][Z+randZ] = 1
						# 				except Exception as er:
						# 					print(er)
print(KK/K)
vox=Vox.from_dense(map)
VoxWriter('test.vox',vox).write()

print(f"Text.vox is ready! {time.time()-now}")
#
# Xmap=np.zeros((self.n,self.HEIGHT,self.n),dtype='B')
# chance=650
# for H in range(self.HEIGHT):
# 	for X in range(self.n):
# 		for Y in range(self.n):
# 			if random.randint(0,chance)==0:
# 				Xmap[X][H][Y]=1
#
# for H in range(self.HEIGHT):
# 	for X in range(self.n):
# 		for Y in range(self.n):
# 			if Xmap[X][H][Y]==1:
# 				aN=5
# 				k=int(aN/2)
# 				clearmassiv=np.zeros((aN,aN,aN),dtype=object)
# 				filledmassiv=np.zeros((aN,aN,aN),dtype=object)
# 				clearmassiv[k][k][k]=1
#
# 				RULES=[{"0":-1,"1":0,"2":0},
# 				       {'0':1,"1":0,"2":0},
# 				       {'0':0,"1":-1,"2":0},
# 				       {'0':0,"1":1,"2":0},
# 				       {'0':0,"1":0,"2":-1},
# 				       {'0':0,"1":0,"2":1}]
#
# 				for rule in RULES:
# 					filledmassiv[2+rule["0"]][2+rule["1"]][2+rule["2"]]=1
#
# 				color=np.array([13,14,15,16,17])[random.randint(0,4)]
#
# 				rolls=random.randint(35,60)
#
# 				while rolls>0:
# 					RX,RY,RH=random.randint(-k,k),random.randint(-k,k),random.randint(-k,k)
# 					if filledmassiv[RX+2][RH+2][RY+2]==1 and clearmassiv[RX+2][RH+2][RY+2]!=1:
# 						clearmassiv[RX+2][RH+2][RY+2]=1
# 						rolls-=1
# 						for rule in RULES:
# 							try:
# 								if filledmassiv[RX+2+rule["0"]][RH+2+rule["1"]][RY+2+rule["2"]]==0:
# 									filledmassiv[RX+2+rule["0"]][RH+2+rule["1"]][RY+2+rule["2"]]=1
# 							except:
# 								pass
#
# 				for indexH,sH in enumerate(clearmassiv):
# 					for indexX,sX in enumerate(sH):
# 						for indexY,sY in enumerate(sX):
# 							if sY==1:
# 								try:
# 									if self.map[X+indexX-k][H+indexH-k][Y+indexY-k] in [1,18,19,20,21,22,23,24,25]:
# 										self.map[X+indexX-k][H+indexH-k][Y+indexY-k]=color
# 								except:
# #									pass