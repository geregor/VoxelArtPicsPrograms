# V 2.0.0 VoxelBot by k.1mi.wam

#IMPORT
import numpy as np
from pyvox.models import Vox, Color
from pyvox.writer import VoxWriter
from noise import snoise3
import random
import math
from city_5x5 import noise_map

class VoxelArtPics():
	def __init__(self):
		self.n = 255
		self.height = 120
		self.seed=random.randint(0,2**12)
		self.map = np.zeros((self.n,self.height,self.n), dtype='B')
		self.height_map = noise_map ( 255*2,addX = 1,addY = 1 )

	def create_a_map( self ):
		for X in range(2):
			for Y in range(2):

				for x in range ( self.n*X,self.n*(X+1) ):
					for y in range ( self.n*Y,self.n*(Y+1) ):
						normal_height = int ( ((self.height_map [ x ] [ y ] + 1) / 2) * self.height )
						for z in range ( normal_height ):
							self.map [ x%self.n ] [ self.height - z - 1 ] [ y%self.n ] = 1
				vox = Vox.from_dense ( self.map )
				VoxWriter ( f'test{X}{Y}.vox',vox ).write ( )
				self.map = np.zeros ( (self.n,self.height,self.n),dtype = 'B' )

Class = VoxelArtPics()
Class.create_a_map()