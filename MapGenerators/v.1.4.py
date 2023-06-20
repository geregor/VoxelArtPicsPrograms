#THIS IS THE SAME FILE AS v.1.3.1 winter, BUT I RECONSTRUCTED THE MODEL OF PROGRAMM!!!
# Version v.1.4
# WAX: k.1mi.wam

from MidpointDisplacement import midpoint_displacement
import DiamondSquare as DS
import numpy as np
from materials import *
from palette.pal import palala
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
import math, random, time
from caves import create_rude
from wetgenerator import create_wet_map

class VoxelArtPics ():

	def __init__(self):
		self.n=255
		self.HEIGHT=120
		self.ROUG=random.randint(33,45)/100
		self.icesmass = []
		self.const = 0.25
		self.wet = create_wet_map(self.n)
		self.heights=np.array(DS.diamond_square(shape=(self.n,self.n),
			                  min_height=1,
			                  max_height=self.HEIGHT,
			                  roughness=self.ROUG))
		self.map = np.zeros((self.n,self.HEIGHT,self.n), dtype='B')
		self.lands_one = np.zeros((self.n,self.n), dtype='B')

	def create_map(self):
		for x in range(self.n):  #Берем линию из высот
			for z in range(self.n):  #Берем точку из линии высот
				#Определяем цвет травы в данной точке
				data = self.wet[x][z][0]
				rles=[  #{'rule':data==0,'except':1},
					{'rule':data<=1,'except':26},
					{'rule':1<data<5,'except':27},
					{'rule':5<=data<9,'except':28},
					{'rule':9<=data<13,'except':29},
					{'rule':13<=data<17,'except':30},
					{'rule':17<=data,'except':31}]
				color = 0
				for i in rles:
					if i['rule'] == True:
						color = i['except']

				if 60 <= self.heights[x][z] < 87:
					self.lands_one[x][z]=int(self.heights[x][z]) #Для деревьев
				for i in range(int(self.heights[x][z])):  #Берем все возможные числа при этой высоте
					if i+1 == int(self.heights[x][z]):
						if i>55:
							self.map[x][-i-1][z]=color
					else:
						self.map[x][-i-1][z]=1
				if i < 55:
					for k in range(55):
						if self.map[x][-k-1][z]==0:
							self.map[x][-k-1][z]=5
							self.wet[x][z][0] = 17
				#if self.map[x][-56][z]==0:
				#	self.map[x][-55][z]=6
				if self.map[x][-55][z] == 1 and self.map[x][-56][z] == 0:
					self.map[x][-56][z] = color
				#	self.icesmass.append([x,z])
		#Чистим чистим
		# for i in range(self.n):
		# 	h=-56
		# 	jsonmass=np.array([
		# 		{"1":[0,0,0],"2":[i,i+1,i-1]},
		# 		{"1":[self.n-1,self.n-1,self.n-1],"2":[i,i+1,i-1]},
		# 		{"1":[i,i+1,i-1],"2":[0,0,0]},
		# 		{"1":[i,i+1,i-1],"2":[self.n-1,self.n-1,self.n-1]}
		# 	])
		# 	for k in range(4):
		# 		f=jsonmass[k]['1']
		# 		s=jsonmass[k]['2']
		# 		ma45=[4,5]
		# 		if i in [0,255] and self.map[f[0]][h-3][s[0]]==5:
		# 			self.map[f[0]][h][s[0]]=5
		# 			self.map[f[0]][h-1][s[0]]=5
		# 			self.map[f[0]][h-2][s[0]]=5
		# 		elif self.map[f[0]][h][s[0]]==4 and \
		# 				(self.map[f[0]][h-1][s[0]] in ma45 and self.map[f[1]][h-1][s[1]] in ma45 and self.map[f[2]][h-1][s[2]] in ma45):
		# 			self.map[f[0]][h][s[0]]=5
		# 			if self.map[f[0]][h-1][s[0]]==4 and \
		# 					(self.map[f[0]][h-2][s[0]] in ma45 and self.map[f[1]][h-2][s[1]] in ma45 and self.map[f[2]][h-2][s[2]] in ma45):
		# 				self.map[f[0]][h-1][s[0]]=5
		# 				if self.map[f[0]][h-3][s[0]]==5:
		# 					self.map[f[0]][h-2][s[0]]=5

	def sort_decorations (self):
		lands_two = np.zeros( ( int( self.n/5 ),int( self.n/5 ) ),dtype='B')
		for x in range(len(lands_two)):
			for z in range(len(lands_two[x])):
				lands_two[x][z]=self.lands_one[x*5][z*5] #Возвращаем все на свои места
				if lands_two[x][z]!=0:
					count=random.randint(0,100)
					randx=random.randint(0,2)
					randz=random.randint(0,2)
					X=x*5+randx
					Z=z*5+randz
					height=self.HEIGHT-int(self.heights[X][Z])-1
					data = self.wet[X][Z][0]
					rles=[  #{'rule':data==0,'except':1},
						{'rule':data<=1,'except':32},
						{'rule':1<data<5,'except':33},
						{'rule':5<=data<9,'except':34},
						{'rule':9<=data<13,'except':35},
						{'rule':13<=data<17,'except':36},
						{'rule':17<=data,'except':37}]
					color=0
					for i in rles:
						if i['rule']==True:
							color=i['except']

					RULES = [
						{"Status": count <= 45, "Material": np.array(make_tree(color), dtype=object)},
						{"Status": 90 < count < 97, "Material": np.array(make_details(), dtype=object)},
						{"Status": count >= 99, "Material": np.array(make_camen(), dtype=object)}
					]
					for item in RULES:
						if item["Status"] and 5<=X<=self.n-5 and 5<=Z<=self.n-5:
							material = item["Material"]
							for index,t in enumerate(material):
								for cord in t:
									self.map[X+cord[0]][height-index+1][Z+cord[1]]=cord[2]

	def create_walls(self):
		for i in range(self.n):
			RULES=[{"X":0,"Y":1,"Z":i},
			       {"X":self.n-1,"Y":1,"Z":i},
			       {"X":i,"Y":1,"Z":0},
			       {"X":i,"Y":1,"Z":self.n-1}]
			for rule in RULES:
				for H in range(self.HEIGHT-1):
					data=self.wet[rule["X"]][rule["Z"]][0]
					rles=[  #{'rule':data==0,'except':1},
						{'rule':data<=1,'except':26},
						{'rule':1<data<5,'except':27},
						{'rule':5<=data<9,'except':28},
						{'rule':9<=data<13,'except':29},
						{'rule':13<=data<17,'except':30},
						{'rule':17<=data,'except':31}]
					color=0
					for i in rles:
						if i['rule']==True:
							color=i['except']

					ANOTHERRULES=np.array([self.map[rule["X"]][-H][rule["Z"]] in [26,27,28,29,30,31],
					              self.map[rule["X"]][-H][rule["Z"]] in [5] and int(self.heights[rule['X']][rule['Z']])==H,
					              self.map[rule["X"]][-H][rule["Z"]] in [5,6] and self.map[rule["X"]][-H+1][rule["Z"]] == 1 and H==55], dtype = object)
					ranges=np.array([{"P":3,"C":color},
					                 {"P":2,"C":18},
					                 {"P":4,"C":19},
					                 {"P":4,"C":20},
					                 {"P":4,"C":21},
					                 {"P":8,"C":22},
					                 {"P":4,"C":23},
					                 {"P":4,"C":24},
					                 {"P":4,"C":25}],dtype=object)
					for index, anrule in enumerate(ANOTHERRULES):
						if anrule:
							j = 0
							if index in [1,2]:
								indices=np.where(ranges=={"P":3,"C":color})
								ranges=np.delete(ranges,indices)
							if index == 2:
								j = 1
							try:
								t=0
								for num in range(len(ranges)):
									for d in range(ranges[num]["P"]):
										if self.map[rule["X"]][-H+d+t+j][rule["Z"]] != 0:
											self.map[rule["X"]][-H+d+t+j][rule["Z"]]=ranges[num]["C"]
									t += ranges[num]["P"]
							except:
								pass
							break

	def add_rudes(self):
		for x in range(int(self.n/5)):
			for y in range(int(self.HEIGHT/5)):
				for z in range(int(self.n/5)):
					if random.randint(0,6)==1 and ((x==0 or x==int(self.n/5)-1) or (z==0 or z==int(self.n/5)-1)):
						color = np.array([13,14,15,16,17])[random.randint(0,4)]
						X,Y,Z=x*5,y*5,z*5
						mass = create_rude()
						for randX in range(5):
							for randY in range(5):
								for randZ in range(5):
									if mass[randX][randY][randZ]==1:
										try:
											if self.map[X+randX][Y+randY][Z+randZ] not in [0,5,6,2,26]:
												self.map[X+randX][Y+randY][Z+randZ] = color
										except:
											pass


	def make_a_flat(self, mass):
		for x in range(self.n): #Взято из v.1.1
			for z in range(self.n):
				massiv=[]
				if ( x > 0 ):
					if ( 0 < z < self.n - 1 ):
						massiv.append(mass[ x - 1 ][ z - 1 ])
						massiv.append(mass[ x - 1 ][ z + 1 ])
					massiv.append(mass[ x - 1 ][ z ])
				if ( 0 < z < self.n - 1 ):
					massiv.append(mass[ x ][ z - 1 ])
					massiv.append(mass[ x ][ z + 1 ])
				if ( x < self.n - 1 ):
					if ( 0 < z < self.n - 1 ):
						massiv.append(mass[ x + 1 ][ z - 1 ])
						massiv.append(mass[ x + 1 ][ z + 1 ])
					massiv.append(mass[ x + 1 ][ z ])

				around=int(sum(massiv)/len(massiv))
				mass[x][z]=around
		return mass

	def create_ices(self):
		percent = 1
		for data in self.icesmass:
			#if random.randint(0,200)<percent:
			if random.randint(0,80)<percent:
				Nrange=random.randint(0,3)
				Nheight=random.randint(2,8)
				ice = 6
				for i in range(Nheight):
					for X in range(-7,7):
						for Y in range(-7,7):
							# if int((math.fabs(X)+math.fabs(Y))/2)<Nrange and data[0]+X<256 and data[1]+Y<256 and self.map[data[0]+X][-55-i][data[1]+Y] not in [1]:
							# 	chance=random.randint(0,Nheight-i)
							# 	if i==0:
							# 		self.map[data[0]+X][-55-i][data[1]+Y]=ice
							# 	elif chance>1 and self.map[data[0]+X][-54-i][data[1]+Y]==ice:
							# 		self.map[data[0]+X][-55-i][data[1]+Y]=ice
							#elif
							if i==0 and Nrange!=0 and int((math.fabs(X)+math.fabs(Y))/2)<5:
								chance=random.randint(0,10)
								if data[0]+X<self.n and data[1]+Y<self.n and chance<4 and self.map[data[0]+X][-55][
									data[1]+Y] not in [1,18,19,20,21,22]:
									self.map[data[0]+X][-55][data[1]+Y]=5
								elif data[0]+X<self.n and data[1]+Y<self.n and chance>4 and self.map[data[0]+X][-55][
									data[1]+Y] not in [1,18,19,20,21,22] and self.map[data[0]+X][-54][
									data[1]+Y] not in [1,2,18,19,20,21,22] and random.randint(0,3) == 1:
									self.map[data[0]+X][-54][data[1]+Y]=ice
		Nheights=np.zeros((self.n,self.n),dtype='B')
		for X in range(self.n):
			for Y in range(self.n):
				for H in range(self.HEIGHT):
					if self.map[X][-H][Y]==ice and self.map[X][-H-1][Y]==0 and H!=55:
						Nheights[X][Y]=H
		# for i in range(2):
		# 	Nheights=self.make_a_flat(Nheights)
		#
		# for X in range(len(Nheights)):  #Берем линию из высот
		# 	for Y in range(len(Nheights[X])):  #Берем точку из линии высот
		# 		for H in range(Nheights[X][Y]):  #Берем все возможные числа при этой высоте
		# 			self.map[X][-55-H][Y]=ice

	def start(self, fill=None):
		allnow = time.time()
		now=time.time()
		self.create_map()

		print(f"Time 1: {int(time.time()-now)}")
		now=time.time()
		self.sort_decorations()

		print(f"Time 2: {int(time.time()-now)}")
		now=time.time()
		self.create_walls()

		#print(f"Time 3: {int(time.time()-now)}")
		#now=time.time()
		#self.create_ices()

		print(f"Time 4: {int(time.time()-now)}")
		now=time.time()
		self.add_rudes()

		print(f"Time 5: {int((time.time()-now))}")
		now=time.time()

		vox=Vox.from_dense(self.map)
		vox.palette=palala()
		VoxWriter('test.vox',vox).write()

		print(f"Time 6: {int(time.time()-now)}")
		print("Text.vox is ready!")
		print(f"За все время: {int(allnow-time.time())}")

Controller = VoxelArtPics()
Controller.start()


