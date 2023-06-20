# V 1.5.1 VoxelBot by k.1mi.wam
import numpy as np
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import random
import math
from matplotlib import pyplot as plt
from noise import snoise3
from skimage.draw import polygon
from datetime import datetime
start_time = datetime.now()

class VoxelArtPics ():

	def __init__(self):
		self.n = 255
		self.HEIGHT = 120
		self.seed = random.randint(0,2**12)
		self.height_map = []
		self.map = np.zeros((self.n,self.HEIGHT,self.n), dtype='B')
		self.decoration_array = []

	def noise_map(self,size,res,seed,octaves=1,persistence=0.5,lacunarity=2.0):
		scale=size/res
		exponent=3
		return np.array([[
			math.pow((
					snoise3(
						(x+0.1)/scale,
						y/scale,
						seed+self.seed,
						octaves=octaves,
						persistence=persistence,
						lacunarity=lacunarity
					)
			),exponent)
			for x in range(size)]
			for y in range(size)

		])

	def palete(self):
		return [Color(157,181,22,255),Color(169,181,14,255),Color(180,192,15,255),Color(185,176,23,255),Color(196,183,14,255),Color(214,199,0,255), Color(207,168,79,255), Color(183,153,34,255), Color(141,163,35,255), Color(32,157,16,255)] #,Color(146,140,44,255)


	def create_map(self):
		np.random.seed(self.seed)
		height_map=self.noise_map(255,1,0,octaves=6,persistence=0.15, lacunarity=3.2)
		self.height_map=height_map
		for ind1,X in enumerate(height_map):
			for ind2, Y in enumerate(X):
				self.height_map[ind1][ind2] = int((Y+1)*int(self.HEIGHT/2))
				for H in range(int((Y+1)*int(self.HEIGHT/2))):
					count=(1/abs(Y-1))*(H+1/self.HEIGHT+1)
					if 0 < count <= 25:
						self.map[ind1][-H-1][ind2] = 1
					elif 25 < count <= 42:
						self.map[ind1][-H-1][ind2] = 2
					elif 42 < count <= 57:
						self.map[ind1][-H-1][ind2] = 3
					elif 57 < count <= 72:
						self.map[ind1][-H-1][ind2] = 4
						self.decoration_array.append([ind1,-H-2,ind2])
					elif 72 < count <= 91:
						self.map[ind1][-H-1][ind2] = 5
						#self.decoration_map.append([ind1,-H-2, ind2])
					elif 91 < count < 100:
						self.map[ind1][-H-1][ind2] = 6
		#plt.imshow(height_map, cmap="gray")
		#plt.show()
	def add_piramide(self):
		cubes = {}
		array = {}
		for X in self.height_map:
			for Y in X:
				if int(Y) not in array:
					array.update({int(Y): 1})
				else:
					array[Y] += 1

		sorted_dict={}
		sorted_keys=sorted(array,key=array.get, reverse=True)

		for w in sorted_keys:
			sorted_dict[w]=array[w]
		data = list(sorted_dict.items())[0]
		print(data)
		last_cord = 0
		new_array = self.height_map >= data[0]
		for index1, X in enumerate(self.height_map):
			for index2, Y in enumerate(X):
				cord=[index2,index2]
				if int(Y) >= int(data[0]):
					#начинаем проверку на куб
					while True:
						if self.height_map[index1][cord[0]] >= int(data[0]) and self.height_map[index1][cord[1]] >= int(data[0]):
							if cord[1]+1 == 255 and cord[0]-1 == -1:
								#print(f"LIMIT CORD : {cord} {index1, index2}")
								break
							if cord[0]-1 != -1:
								cord[0] -= 1
							if cord[1]+1 != 255:
								cord[1] += 1
						elif self.height_map[index1][cord[0]] <= int(data[0]) and self.height_map[index1][cord[1]] >= int(data[0]):
							cord[0] += 1
							#print(f"X - 0 : {cord} {index1, index2}")
							break
						elif self.height_map[index1][cord[0]] >= int(data[0]) and self.height_map[index1][cord[1]] <= int(data[0]):
							cord[1] -= 1
							#print(f"0 - X : {cord} {index1, index2}")
							break
						else:
							#print(f"X - X : {cord} {index1, index2}")
							break


					#Построим квадрат имеем длину одной из сторон...
					razn=cord[1]-cord[0]
					if 135 >= razn >= 30:
						rnge = range(cord[0],cord[1])
						perm = True

						#print(razn)
						if index1+razn < 255:
							for x1 in range(razn):
								for y1 in rnge:
									if abs(self.height_map[index1+x1][y1]-int(data[0])) > 3:
										perm = False
										break

						if perm == True and index1+razn<255:
							clear_massiv = np.zeros((self.n, self.n), dtype='B')
							for x1 in range(razn):
								for y1 in rnge:
									clear_massiv[index1+x1][y1] = 1
							if razn not in list(cubes.keys()):
													#  X1      Y1          X2         Y2
								cubes.update({razn: [[index1, cord[0], index1+razn, cord[1] ]]})
							else:
								cubes[razn].append([index1,cord[0],index1+razn,cord[1]])
		filled_place = []
		js_data = {
			0: [135,75],
			1: [75,30]
		}

		for K in range(len(js_data)):
			our_piramide_key=0
			for key in sorted(list(cubes.keys())):
				#print(key)
				if js_data[K][0] >= key >= js_data[K][1]:
					our_piramide_key=key
					break
			if len(cubes[our_piramide_key])==1:
				random_cords=cubes[our_piramide_key][0]
			else:
				random_cords=cubes[our_piramide_key][random.randint(0,len(cubes[our_piramide_key])-1)]
			RX1,RY1,RX2,RY2=random_cords[0],random_cords[1],random_cords[2],random_cords[3]
			print(f"Выбраны корды {K}")

			clear_massiv=np.zeros((self.n,self.n),dtype='B')
			for x in range(self.n):
				for y in range(self.n):
					if new_array[x][y]==True and RX1<x<RX2 and RY1<y<RY2:
						clear_massiv[x][y]=2
					elif new_array[x][y]==True or (RX1<x<RX2 and RY1<y<RY2):
						clear_massiv[x][y]=1

			print(f"RANDOM CORDS: {random_cords}")
			for Z1 in range(RX2-RX1):
				for X1 in range(RX2-RX1):
					for Y1 in range(RX2-RX1):
						try:
							#self.map[RX1+X1][-data[0]-Z1][RY1+Y1]=2
							self.map[RX1+X1][-int(self.height_map[RX1+X1][RY1+Y1])-Z1][RY1+Y1]=7
						except:
							pass
				if Z1==0:
					filled_place.append([RX1+X1,RY1+Y1])
				RX1+=1
				RX2-=1
				RY1+=1
				RY2-=1
		#
		#
		#  #1
		# our_piramide_key=0
		# for key in sorted(list(cubes.keys())):
		# 	#print(key)
		# 	if key>=75:
		# 		our_piramide_key=key
		# 		break
		# print(cubes.keys())
		#
		# if len(cubes[our_piramide_key])==1:
		# 	random_cords=cubes[our_piramide_key][0]
		# else:
		# 	random_cords=cubes[our_piramide_key][random.randint(0,len(cubes[our_piramide_key])-1)]
		# RX1,RY1,RX2,RY2=random_cords[0],random_cords[1],random_cords[2],random_cords[3]
		# print("Выбраны корды 0")
		#
		# clear_massiv = np.zeros((self.n,self.n), dtype='B')
		# for x in range(self.n):
		# 	for y in range(self.n):
		# 		if new_array[x][y] == True and RX1 < x < RX2 and RY1 < y < RY2:
		# 			clear_massiv[x][y] = 2
		# 		elif new_array[x][y] == True or (RX1 < x < RX2 and RY1 < y < RY2):
		# 			clear_massiv[x][y] = 1
		# plt.imshow(clear_massiv, cmap='gray')
		# plt.show()
		#
		# print(f"RANDOM CORDS: {random_cords}")
		# for Z1 in range(RX2-RX1):
		# 	for X1 in range(RX2-RX1):
		# 		for Y1 in range(RX2-RX1):
		# 			try:
		# 				#self.map[RX1+X1][-data[0]-Z1][RY1+Y1]=2
		# 				self.map[RX1+X1][-int(self.height_map[RX1+X1][RY1+Y1])-Z1][RY1+Y1] = 7
		# 			except:
		# 				pass
		# 	if Z1 == 0:
		# 		filled_place.append([RX1+X1,RY1+Y1])
		# 	RX1+=1
		# 	RX2-=1
		# 	RY1+=1
		# 	RY2-=1
		#
		#
		# 	#2
		# our_piramide_key=0
		# for key in sorted(list(cubes.keys())):
		# 	#print(key)
		# 	if 45 >= key >= 30:
		# 		our_piramide_key=key
		# 		break
		# print(cubes.keys())
		#
		# if len(cubes[our_piramide_key])==1:
		# 	random_cords=cubes[our_piramide_key][0]
		# else:
		# 	random_cords=cubes[our_piramide_key][random.randint(0,len(cubes[our_piramide_key])-1)]
		# RX1,RY1,RX2,RY2=random_cords[0],random_cords[1],random_cords[2],random_cords[3]
		# print("Выбраны корды 0")
		#
		#
		# print(f"RANDOM CORDS: {random_cords}")
		# for Z1 in range(RX2-RX1):
		# 	for X1 in range(RX2-RX1):
		# 		for Y1 in range(RX2-RX1):
		# 			try:
		# 				self.map[RX1+X1][-int(self.height_map[RX1+X1][RY1+Y1])-Z1][RY1+Y1]=7
		# 			except:
		# 				pass
		# 	if Z1 == 0:
		# 		filled_place.append([RX1+X1,RY1+Y1])
		# 	RX1+=1
		# 	RX2-=1
		# 	RY1+=1
		# 	RY2-=1

	def trees_generator(self, num):
		array = []
		match num:
			case 0:
				array = [
					[[0,0,8]],
					[[-1,0,8]],
					[[-1,0,8]],
					[[-1,0,8],[1,0,9],[-1,-2,9],[-3,2,9]],
					[[-1,0,9],[0,0,9],[-1,-1,9],[-2,1,9]]
				]
			case 1:
				array = [
					[[0,0,8]],
					[[0,0,8]],
					[[0,0,8]],
					[[-1,0,8],[-2,0,8],[-2,-2,9],[-4,0,9],[-2,2,9]],
					[[-1,0,9],[-2,0,9],[-3,0,9],[-2,-1,9],[-1,2,9],[0,3,9]],
					[[-2,0,9],[-1,1,9]]
				]
			case 2:
				array = [
					[[0,0,8]],
					[[0,1,8]],
					[[0,0,8],[-1,0,9],[0,-2,9]],
					[[0,0,9],[0,-1,9],[0,-2,9],[-1,-2,9],[2,0,9]],
					[[0,-1,9],[1,-1,9]]
				]
		return array


	def add_decorations(self):
		for data in self.decoration_array:
			#print(f"TREE {data}")
			if random.randint(0,110) == 0 and self.map[data[0]][data[1]][data[2]] == 0 and self.map[data[0]][data[1]-1][data[2]] == 0:
				self.map[data[0]][data[1]][data[2]] = 10
				self.map[data[0]][data[1]-1][data[2]] = 10
			elif random.randint(0,235) == 0 and self.map[data[0]][data[1]][data[2]] == 0:
				randINT = random.randint(0,3)
				tree = self.trees_generator(randINT)
				try:
					for index,t in enumerate(tree):
						for cord in t:
							self.map[data[0]+cord[0]][data[1]-index+1][data[2]+cord[1]] = cord[2]
				except Exception as err:
					print(err)






						#plt.imshow(clear_massiv, cmap="gray" )
						#plt.show()
						#last_cord = cord

						#plt.imshow(new_array,cmap="gray")
						#plt.show()






	def start(self):
		self.create_map()
		self.add_piramide()
		self.add_decorations()
		print(f"RENDERING {self.seed} SEED")
		vox=Vox.from_dense(self.map)
		vox.palette = self.palete()
		VoxWriter('test.vox',vox).write()

		end_time=datetime.now()
		print('Duration: {}'.format(end_time-start_time))

Player = VoxelArtPics()
Player.start()