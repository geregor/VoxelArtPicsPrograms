# V 1.5 VoxelBot by k.1mi.wam
import numpy as np
from trees import create_tree
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import random
import math
from noise import snoise3
from pal import palala
from MapGenerators.caves import create_rude

class VoxelArtPics ():

	def __init__(self):
		self.seed = random.randint(0,2**20)
		self.n = 255
		self.HEIGHT = 120
		self.ROUG=random.randint(10,20)/100
		self.map = np.zeros((self.n,self.HEIGHT,self.n), dtype='B')
		self.height_map = []
		self.decoration_map = []

	def noise_map(self, size,res,seed,octaves=1,persistence=0.5,lacunarity=2.0):
		scale=size/res
		exponent = 3
		return np.array([[
			math.pow((
			snoise3(
			(x+0.1)/scale,
				y/scale,
				seed+self.seed,
				octaves=octaves,
				persistence=persistence,
				lacunarity=lacunarity
			) + 0.15 *
			snoise3(
				(x+0.1)/scale,
				y/scale,
				seed+self.seed,
				octaves=octaves*2,
				persistence=persistence*2,
				lacunarity=lacunarity+0.05
			)
			+ 0.05 *
			snoise3(
				(x+0.1)/scale,
				y/scale,
				seed+self.seed,
				octaves=octaves*3,
				persistence=persistence*2,
				lacunarity=lacunarity+0.25
			)
		),exponent)
			for x in range(size)]
			for y in range(size)

		])

	def create_map(self):
		np.random.seed(self.seed)
		height_map=self.noise_map(255,4,0,octaves=6,persistence=0.4,lacunarity=1.95)
		self.height_map = height_map
		print(len(height_map))
		land_mask=height_map>0
		for ind1,X in enumerate(height_map):
			for ind2, Y in enumerate(X):
				for H in range(int((Y+1)*int(self.HEIGHT/2))):
					count=(1/abs(Y-1))*(H+1/self.HEIGHT+1)
					if 0 < count <= 14:
						self.map[ind1][-H-1][ind2] = 1
					elif 14 < count <= 32:
						self.map[ind1][-H-1][ind2] = 2
					elif 32 < count <= 48:
						self.map[ind1][-H-1][ind2] = 3
					elif 48 < count <= 56:
						self.map[ind1][-H-1][ind2] = 4
					elif 56 < count <= 64:
						self.map[ind1][-H-1][ind2] = 5
						self.decoration_map.append([ind1,-H-2, ind2])
					elif 64 < count < 100:
						self.map[ind1][-H-1][ind2] = 6

	def add_water(self):
		water_map = self.height_map < -0.16
		for ind1, X in enumerate(self.height_map):
			for ind2,Y in enumerate(X):
				if water_map[ind1][ind2]:
					for i in range(50):
						if self.map[ind1][-i-1][ind2] == 0:
							self.map[ind1][-i-1][ind2] = 3


	def add_rudes(self):
		for x in range(int(self.n/5)):
			for y in range(int(self.HEIGHT/5)):
				for z in range(int(self.n/5)):
					if random.randint(0,6)==1:# and ((x==0 or x==int(self.n/5)-1) or (z==0 or z==int(self.n/5)-1)):
						color = np.array([10,11,12,13])[random.randint(0,3)]
						X,Y,Z=x*5,y*5,z*5
						mass = create_rude()
						for randX in range(5):
							for randY in range(5):
								for randZ in range(5):
									if mass[randX][randY][randZ]==1:
										try:
											if self.map[X+randX][Y+randY][Z+randZ] not in [0,4,5,6,7,8,9]:
												self.map[X+randX][Y+randY][Z+randZ] = color
										except:
											pass



	def add_decorations(self):
		for data in self.decoration_map:
			if random.randint(0,300) == 0:
				if random.randint(0,3) == 0:
					self.map[data[0]][data[1]][data[2]] = 7
					self.map[data[0]][data[1]-1][data[2]] = 8
				else:
					self.map[data[0]][data[1]][data[2]] = 8
			elif random.randint(0,5000) == 0:
				rand = random.randint(0,10)
				#print(rand)
				one_rand=random.randint(0,3)
				if 0 < rand <= 2: #Три кости
					try:
						mas = {0: [[-1,0],[-2,0]],
						       1: [[1,0],[2,0]],
						       2: [[0,-1],[0,-2]],
						       3: [[0,1],[0,2]]}
						for i in range(2):
							self.map[data[0]][data[1]-i][data[2]] = 9
						self.map[data[0]+mas[one_rand][0][0]][data[1]-2][data[2]+mas[one_rand][0][1]] = 9
						self.map[data[0]+mas[one_rand][1][0]][data[1]-2][data[2]+mas[one_rand][1][1]] = 9
					except:
						pass
				elif 2 < rand < 5: #Две кости
					try:
						fx, fy = False, False
						if random.randint(0,1) == 0:
							#Горизонтально
							fx = True
						else:
							#Вертикально
							fy = True
						massiv = []
						move = []
						A = [-2,2]
						random.shuffle(A)
						if fx:
							for i in A:
								if self.map[data[0]+i][data[1]+1][data[2]] != 0:
									massiv = [i,0]
									move = [0,int(i/2*-1)]
									break
						elif fy:
							for i in A:
								if self.map[data[0]][data[1]+1][data[2]+i] != 0:
									massiv = [0,i]
									move = [int(i/2*-1),0]
									break

						for i in range(3):
							self.map[data[0]][data[1]-i][data[2]] = 9
							self.map[data[0]+massiv[0]][data[1]-i][data[2]+massiv[1]] = 9

						for i in [1,2]:
							#print(f"X: {data[0]+move[0]*i}, Y: {data[1]-3}, Z: {data[2]+move[1]*i}, F: {fx,fy}, M1: {massiv}, I: {i}, M2: {move}\n"
							 #     f"X: {data[0]+massiv[0]+move[0]*i}, Y: {data[1]-3}, Z: {data[2]+massiv[1]+move[1]*i}")
							self.map[data[0]+move[0]*i][data[1]-3][data[2]+move[1]*i] = 9
							self.map[data[0]+massiv[0]+move[0]*i][data[1]-3][data[2]+massiv[1]+move[1]*i] = 9
					except Exception as err:
						print(err)
				#elif 5 < rand < 10: #Одна кость



	def start(self):

		self.create_map()
		self.add_water()
		self.add_decorations()
		#self.add_rudes()
		vox=Vox.from_dense(self.map)
		vox.palette=palala()
		VoxWriter('test.vox',vox).write()

		print(f"MAP SEED - 001{self.seed}")

Controller = VoxelArtPics()
Controller.start()

