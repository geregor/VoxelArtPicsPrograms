# City 5x5 Generator

#IMPORT
import matplotlib.pyplot as plt
import numpy as np
from noise import snoise2
import math

plt.style.use('grayscale')

def noise_map (size,addX=0,addY=0,lacunarity=2.0,persistence=0):
	arr = np.array([
		[
			math.pow(
				snoise2(
					addX+x/size,
					addY+y/size,
					octaves=1,
					lacunarity=lacunarity,
					persistence=persistence,
					base=0
				) + 0.3 * snoise2(
					addX+1+x/size,
					addY+1+y/size,
					octaves=2,
					lacunarity=lacunarity+0.5,
					persistence=persistence+4
				) + 0.1 * snoise2(
					addX+1+x/size,
					addY+1+y/size,
					octaves=3,
					lacunarity=lacunarity+0.8,
					persistence=persistence+2
				),3) for x in range(size)]
		for y in range(size)
	])
	fig,ax = plt.subplots ( )

	ax.imshow ( arr )

	plt.show ( )
	return arr

