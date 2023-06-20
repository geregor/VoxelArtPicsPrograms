# V 1.5.2 VoxelBot by k.1mi.wam

#IMPORT
import numpy as np
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
from noise import pnoise2, snoise3
import random
import math
from MapGenerators.wetgenerator import create_wet_map
from MapGenerators.materials import make_camen

class VoxelArtPics():

	def __init__(self):
		self.n = 255
		self.height = 120
		self.seed=random.randint(0, 2**12)
		self.map = np.zeros((self.n,self.height,self.n), dtype='B')
		self.wet=create_wet_map(self.n)
		self.height_map=[]

	def noise_map(self,size,res,seed,octaves=1,persistence=0.5,lacunarity=2.0):
		scale=size/res
		exponent=3
		return np.array([
			[   math.pow(
				snoise3(x/scale, y/scale,seed+self.seed, octaves=octaves, persistence=persistence, lacunarity=lacunarity),
				exponent) for y in range(size)
			] for x in range(size)
		])

	def create_map(self):
		np.random.seed(self.seed)
		height_map=self.noise_map(255,1,0,octaves=6,persistence=0.15,lacunarity=1.2)
		self.height_map=height_map
		for ind1,X in enumerate(height_map):
			for ind2, Y in enumerate(X):
				self.height_map[ind1][ind2]=int((Y+1)*int(self.height/2))
				for H in range(int((Y+1)*int(self.height/2))):
					count = (1/abs(Y-1))*(H+1/self.height+1)
					#print(int(count))
					if 0<count<=25:
						self.map[ind1][-H-1][ind2]=1
					elif 25<count<=42:
						self.map[ind1][-H-1][ind2]=2
					elif 42<count<=57:
						self.map[ind1][-H-1][ind2]=3
					elif 57<count<=72:
						self.map[ind1][-H-1][ind2]=4
					elif 72<count<=91:
						self.map[ind1][-H-1][ind2]=5
					elif 91<count:
						self.map[ind1][-H-1][ind2]=6
		# print(pnoise3(self.n,self.n,self.height))
		#
		# height_map=self.noise_map(255,1,0,octaves=6,persistence=0.15,lacunarity=3.2)
		# self.height_map=height_map
		# for ind1,X in enumerate(height_map):
		# 	for ind2, Y in enumerate(X):
		# 		self.height_map[ind1][ind2]=int((Y+1)*int(self.height/2))
		# 		for H in range(int((Y+1)*int(self.height/2))):
		# 			try:
		# 				self.map[ind1][-H-1][ind2] = 1
		# 			except:
		# 				pass

	def create_fence(self):
		count = int( (self.n-2)/10 )
		json = [{"X":1, "X1": 10, "Y": 1, "Y1": 0, "range": [range(2),range(7)], "E": [range(0,2),range(0,3)], "K": [7,0]},
		        {"X":252, "X1": 0, "Y": 1, "Y1": 10, "range": [range(7),range(2)], "E": [range(0,3),range(1,2)], "K": [0,7]},
		        {"X":254, "X1": -10, "Y": 254, "Y1": 0, "range": [range(-2,0),range(-7,0)], "E": [range(-2,0),range(-3,0)], "K": [-7,0]},
		        {"X":3, "X1": 0, "Y": 253, "Y1": -10, "range": [range(-7,0),range(-2,0)], "E": [range(-3,0),range(-2,0)], "K": [0,-7]}]
		for data in json:
			print(data)
			X0 = data["X"]
			Y0 = data["Y"]
			for i in range(count):
				for k in data["range"][0]: #Ширина
					for d in data["range"][1]: #Длина
						for m in range(25):
							try:
								self.map[X0+d][ -int(self.height_map[X0+d][Y0+k])-m ][Y0+k] = 7
							except:
								pass
								#print(X0,Y0)

				for g in range(2):
					for k in data["E"][0]: #Ширина
						for d in data["E"][1]: #Длина
							self.map[ X0+d+data["K"][0] ] [ -int(self.height_map[X0+d+data["K"][0]][Y0+k+data["K"][1]])-8*(g+1) ] [ Y0+k+data["K"][1] ] = 7

				X0 += data["X1"]
				Y0 += data["Y1"]

	def create_garden(self):
		border = 32
		R = 6
		rang = 21
		count = int((self.n-border)/(R+rang))
		for X in range(count):
			for Y in range(count):
				self.create_grow(border+(R+rang)*Y+random.randint(-4,4),border+(R+rang)*X+random.randint(-4,4),R)

		print(count)

	def create_rocky(self,X0,Y0,Z0):
		m=[]
		for ind, i in enumerate(range(11)):
			m.append(int(100-abs((5-ind)) * 10-27) / 100)
		for ind, perc in enumerate(m):
			for Z in range(10):
				for h in range(abs((Z // 5) * 4-Z % 5)):
					c = 0
					for index, rule in enumerate(self.create_rules(ind, h, Z)):
						if Z-1>0 and rule and self.map[Z+(-2+(-2-((index-1) // 3)+(index % 3)+(index // 3)+2 * (index in [3, 6, 9])))][h-1 * ((index // 3)==1 and (index % 3)==0)+1 * ((index // 9)==1)][ind-1]==22:
							c+=1
					if c==0: K=random.random()
					else: K=random.random() * pow(1 / c, (1 / c))
					if K<perc:
						self.map[X0+Z][-int(self.height_map[X0+Z][Z0+ind])-h-1][Z0+ind]=22

	def create_rules(self, X, H, Z):
		rules=[
			H-1>0 and Z-1>0,
			H-1>0,
			H-1>0,
			Z-1>0,
			True,
			True,
			X-1>0 and Z-1>0,
			True,
			True
		]
		return rules

	def create_grow(self,X0:int,Y0:int,R:int = 6, growK:int = 40):
		data=self.wet[X0][Y0]
		if R != 0:
			rles=[  #{'rule':data==0,'except':1},
				{'rule':data<=1,'except':13},
				{'rule':1<data<5,'except':12},
				{'rule':5<=data<9,'except':11},
				{'rule':9<=data<13,'except':10},
				{'rule':13<=data<17,'except':9},
				{'rule':17<=data,'except':8}]
			color=0
			for i in rles:
				if i['rule']==True:
					color=i['except']

			for H in range(7):
				for Y1 in range(-R,R+1):
					for X1 in range(-R,R+1):
						if math.sqrt(Y1**2+X1**2)<=R:
							#self.map[X0+X1][-int(self.height_map[X0+X1][Y0+Y1])-H][Y0+Y1] = 3
							self.map[X0+X1][-int(self.height_map[X0][Y0]-2)-H][Y0+Y1]=color

			for H in range(0,R+1):
				R1=int(math.sqrt(R**2-H**2))
				for X1 in range(-R1,R1+1):
					for Y1 in range(-R1,R1+1):
						if math.sqrt(Y1**2+X1**2)<=R1:
							self.map[X0+X1][-int(self.height_map[X0][Y0])-5-H][Y0+Y1]=color

			grow_massiv=[[X0,Y0,-int(self.height_map[X0][Y0])-11]]
		else:
			grow_massiv=[[X0,Y0,-int(self.height_map[X0][Y0])]]

		results={
			1:[-1,0,0],
			2:[1,0,0],
			3:[0,-1,0],
			4:[0,1,0],
			5:[0,0,-1]
		}

		while growK>0 and len(grow_massiv)>0:
			rles=[  #{'rule':data==0,'except':1},
				{'rule':data<=1,'except':19},
				{'rule':1<data<5,'except':18},
				{'rule':5<=data<9,'except':17},
				{'rule':9<=data<13,'except':16},
				{'rule':13<=data<17,'except':15},
				{'rule':17<=data,'except':14}]
			color=0
			for i in rles:
				if i['rule']==True:
					color=i['except']

			X0,Y0,H0=grow_massiv[0][0],grow_massiv[0][1],grow_massiv[0][2]
			#print(X0,Y0,H0)
			if random.randint(1,10)<=9:  #Растим росток
				if self.map[X0][H0][Y0] == 0:
					self.map[X0][H0][Y0] = color

				RK=random.randint(1,5)
				for i in range(3):
					grow_massiv[0][i]+=results[RK][i]
			else:
				grow_massiv.pop(0)
				if growK>0:
					if random.randint(0,1)==1:
						grow_massiv.append([X0-1,Y0,H0])
						grow_massiv.append([X0+1,Y0,H0])
					else:
						grow_massiv.append([X0,Y0-1,H0])
						grow_massiv.append([X0,Y0+1,H0])
					growK-=1
				else:
					break

	def create_grass(self,X0,X1, nmap):
		for X in range(X0,X1):
			for Y in range(X0,X1):
				data=self.wet[X][Y]
				rles=[  #{'rule':data==0,'except':1},
					{'rule':data<=1,'except':19},
					{'rule':1<data<5,'except':18},
					{'rule':5<=data<9,'except':17},
					{'rule':9<=data<13,'except':16},
					{'rule':13<=data<17,'except':15},
					{'rule':17<=data,'except':14}]
				color=0
				for i in rles:
					if i['rule']==True:
						color=i['except']

				data = nmap[X][Y]
				rles=[  #{'rule':data==0,'except':1},
					{'rule':data<=0,'except':0},
					{'rule':0<data<0.03,'except':1},
					{'rule':0.03<=data<0.09,'except':2},
					{'rule':0.09<=data<0.2,'except':3},
					{'rule':0.2<=data,'except':4}]
				for i in rles:
					if i['rule']==True:
						randH=i['except']

				randH = random.randint(0,randH)
				for H in range(randH):
					if self.map[X][-int(self.height_map[X][Y])-H][Y] == 0:
						self.map[X][-int(self.height_map[X][Y])-H][Y] = color

	def create_rock(self,X0,Y0):
		rock = make_camen(20,21)
		for index,t in enumerate(rock):
			for cord in t:
				if self.map[X0+cord[0]][-int(self.height_map[X0+cord[0]][Y0+cord[1]])-index+1][Y0+cord[1]] == 0:
					self.map[X0+cord[0]][-int(self.height_map[X0+cord[0]][Y0+cord[1]])-index+1][Y0+cord[1]]=cord[2]

	def create_decorations(self):
		noise_map = self.noise_map(255,1,seed=random.randint(0,2**8),octaves=6,persistence=0.15,lacunarity=1.2)
		self.create_grass(0,self.n,noise_map)
		for i in range(125):
			randX,randY=random.randint(32,self.n-33),random.randint(32,self.n-33)
			self.create_rock(randX,randY)
		for i in range(15):
			randX,randY=random.randint(32,self.n-33),random.randint(32,self.n-33)
			self.create_rocky(randX,-int(self.height_map[randX][randY]),randY)
		# for i in range(45, 85):
		# 	randX, randY = random.randint(32,self.n-33), random.randint(32,self.n-33)
		# 	self.create_grass(randX,randY,0)

	def create_palete(self):#                                                                                                                                                  морковь                                                                                                                                 трава моркови
		return [Color(120,86,24,255),Color(133,98,37,255),Color(155,119,58,255),Color(174,127,51,255),Color(188,142,69,255),Color(199,155,90,255),Color(178,216,98,255),Color(205,120,50,255),Color(203,118,50,255),Color(210,120,51,255),Color(216,123,52,255),Color(223,124,54,255),Color(229,125,55,255),Color(35,144,28,255),Color(36,153,29,255),Color(36,159,30,255),Color(36,166,31,255),Color(37,174,32,255),Color(38,181,33,255),Color(150,129,77,255),Color(163,135,58,255),Color(153,133,105,255)]

	def start(self):
		print("Начато")
		self.create_map()
		print("Карта создалась")
		self.create_fence()
		print("Забор сделан")
		self.create_garden()
		print("Огород посажен")
		self.create_decorations()
		print("Декорации посаженны")
		vox = Vox.from_dense( self.map )
		vox.palette = self.create_palete()

		VoxWriter('test.vox',vox).write()

Object = VoxelArtPics()
Object.start()