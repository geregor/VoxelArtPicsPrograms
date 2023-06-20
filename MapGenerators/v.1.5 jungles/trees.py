import random
from random import randint as RINT
import math
c1 = 5 #Дуб
c2 = 6 #Зелень



def create_tree():
	c = RINT(7,24) #Высота дерев
	tree = []
	k = -1
	for i in range(c):
		s=[[0,0,c1],[1,0,c1],[0,1,c1],[1,1,c1]]
		a = RINT(0,16)
		#print(k,i)
		if k != i:
			match a:
				case 0:
					randX = RINT(-4,3)
					randY = RINT(-4,3)
					if randX >= 0:
						randX += 2
					if randY >= 0:
						randY += 2
					#Берем точку на дереве которая будет ближе к данной
					l = 10
					kords = 0
					for ind, o in enumerate([[0,0],[1,0],[0,1],[1,1]]):
						if math.sqrt((randX-o[0])**2+(randY-o[1])**2) < l:
							l = math.sqrt((randX-o[0])**2+(randY-o[1])**2)
							kords = o
					for Z in range(-2,0):
						best = [1.25,[0,0]]
						massiv = [[0,0,c1],[1,0,c1],[0,1,c1],[1,1,c1]]
						for X in range(min(kords[0],randX),max(kords[0],randX)):
							for Y in range(min(kords[1],randY),max(kords[1],randY)):
								if (kords[0]-X)**2+(kords[1]-Y)**2 != 0:
									K_Podobiya = math.sqrt((kords[0]-randX*((3-abs(Z))/3))**2+(kords[1]-randY*((3-abs(Z))/3))**2)/math.sqrt((kords[0]-X)**2+(kords[1]-Y)**2)
									#print(f"K : math.sqrt(({kords[0]}-{randX}*{(3-abs(Z))/3}**2+({kords[1]}-{randY}*{(3-abs(Z))/3} ")
									if 0.55 <= K_Podobiya <= 1.46:
										massiv.extend([[X,Y,c1]])
										#best[0] = K_Podobiya
										#best[1] = [X,Y]
										#print(f"Z: {Z} kords: {kords}, X: {X}, Y: {Y}, randX: {randX}, randY: {randY}")
										#print(K_Podobiya)
						#print(massiv)
						tree.append(massiv)
						#print(best[1][0],best[1][1])
						#tree.append([[best[1][0],best[1][1],c1],[0,0,c1],[1,0,c1],[0,1,c1],[1,1,c1]])

								#if kords[0]+X ==  and kords[1]+Y


					s_clone = [[0,0,c1],[1,0,c1],[0,1,c1],[1,1,c1]]
					s_clone.extend([[randX-2,randY,c2],[randX-1,randY,c2],[randX-1,randY-1,c2],[randX-1,randY+1,c2],[randX,randY,c1],[randX,randY-2,c2],[randX,randY-1,c2],[randX,randY+1,c2],[randX,randY+2,c2],[randX+1,randY,c2],[randX+1,randY-1,c2],[randX+1,randY+1,c2],[randX+2,randY,c2]])
					tree.append(s_clone)
					s_clone2 = [[0,0,c1],[1,0,c1],[0,1,c1],[1,1,c1]]
					s_clone2.extend([[randX-1,randY,c2],[randX,randY+1,c2],[randX,randY,c2],[randX,randY-1,c2],[randX+1,randY,c2]])
					tree.append(s_clone2)
					k = i + 1
				case _:
					tree.append(s)
	#Делаем макушку
	tree.append([
		[-5,0,c2], [-5,1,c2], [-4,3,c2], [-4,2,c2], [-4,1,c2], [-4,0,c2], [-4,-1,c2], [-4,-2,c2],
		[-3,4,c2], [-3,3,c2], [-3,2,c2], [-3,1,c2], [-3,0,c2], [-3,-1,c2], [-3,-2,c2], [-3,-3,c2],
		[-2,5,c2], [-2,4,c2], [-2,3,c2], [-2,2,c2], [-2,1,c2], [-2,0,c2], [-2,-1,c2], [-2,-2,c2], [-2,-3,c2], [-2,-4,c2],
		[-1,5,c2], [-1,4,c2], [-1,3,c2], [-1,2,c2], [-1,1,c2], [-1,0,c2], [-1,-1,c2], [-1,-2,c2], [-1,-3,c2], [-1,-4,c2],
		[0,6,c2],[0,5,c2],[0,4,c2],[0,3,c2],[0,2,c2],[0,1,c2],[0,0,c2],[0,-1,c2],[0,-2,c2],[0,-3,c2],[0,-4,c2],[0,-5,c2],
		[1,6,c2],[1,5,c2],[1,4,c2],[1,3,c2],[1,2,c2],[1,1,c2],[1,0,c2],[1,-1,c2],[1,-2,c2],[1,-3,c2],[1,-4,c2],[1,-5,c2],
		[2,5,c2],[2,4,c2],[2,3,c2],[2,2,c2],[2,1,c2],[2,0,c2],[2,-1,c2],[2,-2,c2],[2,-3,c2],[2,-4,c2],
		[3,5,c2],[3,4,c2],[3,3,c2],[3,2,c2],[3,1,c2],[3,0,c2],[3,-1,c2],[3,-2,c2],[3,-3,c2],[3,-4,c2],
		[4,4,c2],[4,3,c2],[4,2,c2],[4,1,c2],[4,0,c2],[4,-1,c2],[4,-2,c2],[4,-3,c2],
		[6,0,c2],[6,1,c2],[5,3,c2],[5,2,c2],[5,1,c2],[5,0,c2],[5,-1,c2],[5,-2,c2]
	])
	tree.append([
		[-4,0,c2],[-4,1,c2],[-3,3,c2],[-3,2,c2],[-3,1,c2],[-3,0,c2],[-3,-1,c2],[-3,-2,c2],
		[-2,4,c2],[-2,3,c2],[-2,2,c2],[-2,1,c2],[-2,0,c2],[-2,-1,c2],[-2,-2,c2],[-2,-3,c2],
		[-1,4,c2],[-1,3,c2],[-1,2,c2],[-1,1,c2],[-1,0,c2],[-1,-1,c2],[-1,-2,c2],[-1,-3,c2],
		[0,5,c2],[0,4,c2],[0,3,c2],[0,2,c2],[0,1,c2],[0,0,c2],[0,-1,c2],[0,-2,c2],[0,-3,c2],[0,-4,c2],
		[1,5,c2],[1,4,c2],[1,3,c2],[1,2,c2],[1,1,c2],[1,0,c2],[1,-1,c2],[1,-2,c2],[1,-3,c2],[1,-4,c2],
		[2,4,c2],[2,3,c2],[2,2,c2],[2,1,c2],[2,0,c2],[2,-1,c2],[2,-2,c2],[2,-3,c2],
		[3,4,c2],[3,3,c2],[3,2,c2],[3,1,c2],[3,0,c2],[3,-1,c2],[3,-2,c2],[3,-3,c2],
		[5,0,c2],[5,1,c2],[4,3,c2],[4,2,c2],[4,1,c2],[4,0,c2],[4,-1,c2],[4,-2,c2]
	])
	tree.append([
		[-3,0,c2],[-3,1,c2],[-2,3,c2],[-2,2,c2],[-2,1,c2],[-2,0,c2],[-2,-1,c2],[-2,-2,c2],
		[-1,3,c2],[-1,2,c2],[-1,1,c2],[-1,0,c2],[-1,-1,c2],[-1,-2,c2],
		[0,4,c2],[0,3,c2],[0,2,c2],[0,1,c2],[0,0,c2],[0,-1,c2],[0,-2,c2],[0,-3,c2],
		[1,4,c2],[1,3,c2],[1,2,c2],[1,1,c2],[1,0,c2],[1,-1,c2],[1,-2,c2],[1,-3,c2],
		[2,3,c2],[2,2,c2],[2,1,c2],[2,0,c2],[2,-1,c2],[2,-2,c2],
		[4,0,c2],[4,1,c2],[3,3,c2],[3,2,c2],[3,1,c2],[3,0,c2],[3,-1,c2],[3,-2,c2]
	])
	return tree

