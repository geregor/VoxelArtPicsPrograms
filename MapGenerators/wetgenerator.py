from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import numpy as np
import random, math, time
from numba import njit

@njit
def sort(wet,n,const):
	for j in range(25): #Сортировка
		#print(j)
		for X0 in range(n):
			for Y0 in range(n):
				#print(f"Сортировка: {(X0/n)}% I: {j}")
				count=0
				col=wet[X0][Y0]
				# for i in range(5**2):
				# 	x1=((i//5)%5)-2
				# 	y1=(i%5)-2
				# 	try:
				# 		if wet[X0+x1][Y0+y1]==col:
				# 			count+=1
				# 	except:
				# 		pass
				NX,EX = X0-2,X0+2
				NY,EY = Y0-2,Y0+2
				if X0-2 < 0:
					NX = 0
				if X0+3 > n-1:
					EX = n-1
				if Y0-2 < 0:
					NY = 0
				if Y0+3 > n-1:
					EY = n-1
				for i in range(NY,EY+1):
					#print(array,NX, EX, NY, EY, i)
					count += len(np.argwhere(wet[i][NX:EX+1]==col))
				if count/25<const:
					wet[X0][Y0]=0
					array=np.argwhere(wet==0)
					getN=random.randint(0,len(array)-1)
					wet[array[getN][0]][array[getN][1]] = col
	return wet
@njit
def good_place(wet,n):
	for X0 in range(n): #Выравнивание
		for Y0 in range(n):
			count = -1
			NX,EX=X0-1,X0+1
			NY,EY=Y0-1,Y0+1
			if X0-1<0:
				NX=0
			if X0+2>n-1:
				EX=n-1
			if Y0-1<0:
				NY=0
			if Y0+2>n-1:
				EY=n-1
			for i in range(NY,EY+1):
				count+=len(np.argwhere(wet[i][NX:EX+1]==1))
			if count > 5 and wet[X0][Y0] == 0:
				#print(count, X0,Y0)
				wet[X0][Y0] = 1
	return wet
@njit
def highground(wet,n, clearmassiv):
	for X0 in range(n): #Высота в данной точке
		for Y0 in range(n):
			#print(X0,Y0)

			R = 1
			#
			# nowmassiv=[]
			# NX,EX=X0-1,X0+1
			# NY,EY=Y0-1,Y0+1
			# if X0-1<0:
			# 	NX=0
			# if X0+2>n-1:
			# 	EX=n-1
			# if Y0-1<0:
			# 	NY=0
			# if Y0+2>n-1:
			# 	EY=n-1
			# for i in range(NY,EY+1):
			# 	array = np.argwhere(wet[i][NX:EX+1]!=0)
			# 	for k in array:
			# 		nowmassiv.append(clearmassiv[X0+k[0]-2][Y0+k[1]-2])
			C = True
			if not wet[X0][Y0]:
				while C:
					for RX in range(0,R):
						for RY in range(0,R):
							if 0<X0+RX<n and 0<Y0+RY<n:
								if (abs(RX)+abs(RY))/2<R:
									for z in [-1,1]:
										if wet[X0+RX*z][Y0+RY*z]==0:
											wet[X0][Y0]=R
											clearmassiv[X0][Y0]=R
											R=1
											C=False
					R+=1
	return wet

# def highground(wet,n, clearmassiv):
# 	for X0 in range(n): #Высота в данной точке
# 		for Y0 in range(n):
# 			#print(X0,Y0)
#
# 			R = 1
#
# 			nowmassiv=[]
#
# 			for t in range(3**2):
# 				DX=((t//3)%3)-1
# 				DY=(t%3)-1
# 				if 0<X0+DX<n and 0<Y0+DY<n:
# 					if clearmassiv[X0+DX][Y0+DY]!=0:
# 						nowmassiv.append(clearmassiv[X0+DX][Y0+DY])
#
# 			if len(nowmassiv)!= 0: #Если рядом есть уже готовые точки
# 				cond = False
# 				for data in nowmassiv:
# 					for RX in range(-data,data):
# 						for RY in range(-data,data):
# 							if (abs(RX)+abs(RY))/2<data and wet[X0+RX][Y0+RY]==0:
# 								wet[X0][Y0]=data
# 								clearmassiv[X0][Y0]=data
# 								cond = True
# 				if not cond: #Если в nowmassiv не нашлось точк
# 					while C:
# 						if R not in nowmassiv:
# 							for RX in range(-R,R):
# 								for RY in range(-R,R):
# 									if 0<X0+RX<n and 0<Y0+RY<n:
# 										if (abs(RX)+abs(RY))/2<R and wet[X0+RX][Y0+RY]==0:
# 											wet[X0][Y0]=R
# 											clearmassiv[X0][Y0]=R
# 											R=1
# 											C=False
# 						R += 1
# 			elif len(nowmassiv) == 0: #Это совсем новая точка
# 				while C:
# 					for RX in range(-R,R):
# 						for RY in range(-R,R):
# 							if 0<X0+RX<n and 0<Y0+RY<n:
# 								if (abs(RX)+abs(RY))/2<R and wet[X0+RX][Y0+RY]==0:
# 									wet[X0][Y0]=R
# 									clearmassiv[X0][Y0]=R
# 									R=1
# 									C=False
# 					R += 1
# 	return wet

def create_wet_map(n=255,const=0.5):
	now = time.time()
	wet=np.zeros((n,n),dtype="B")
	clearmassiv=np.zeros((n,n),dtype="B")
	for X0 in range(n): #Случайное распределение
		for Y0 in range(n):
			rint=random.randint(1,10)
			if rint < 8:
				wet[X0][Y0] = 1
	#print("Сортировка")
	wet = sort(wet,n,const)

	#print("Выравнивание")
	wet = good_place(wet,n)
	#print("Высота в данной точке")
	wet = highground(wet,n,clearmassiv)
	print(f"Wetgenerator закончил работу ({int(now-time.time())})")
	return wet

if __name__ == '__main__':
    create_wet_map()

# for X0 in range(n): #Чистка
# 	for Y0 in range(n):
# 		k = 0
# 		col=wet[X0][Y0][0]
# 		for i in range(3**2):
# 			x1=((i//3)%3)-1
# 			y1=(i%3)-1
# 			if not x1==y1==0:
# 				try:
# 					if wet[X0+x1][Y0+y1][0]==col:
# 						k += 1
# 				except:
# 					pass
# 				#print(k)
# 		if k>6 and wet[X0][Y0][0]==0:
# 			wet[X0][Y0][0]=1
# 		elif k<2 and wet[X0][Y0][0]==1:
# 			wet[X0][Y0][0]=0

