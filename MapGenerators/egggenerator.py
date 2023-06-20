from pyvox.models import Vox
from pyvox.writer import VoxWriter
import numpy as np
import math
from art import tprint

def main():
    tprint("VoxelArtPics")
    n = int(input("Write the size of the map (No more than 256): "))  # 80
    voxel_map = np.zeros((n, n, n), dtype="B")

    R = int(input("Write the radius of the egg (Preferably no more than 100): "))  # 20
    # Координаты середины начального шара
    CX, CY, CZ = int(n/2), int(n/2), n - R - 5

    # Нижняя часть
    for RZ in range(R):
        for RX in range(-R, R + 1):
            for RY in range(-R, R + 1):
                if math.sqrt(RX**2 + RY**2) <= math.sqrt(R**2 - RZ**2) and 0 <= CX + RX < n and 0 <= CY + RY < n and 0 <= CZ + RZ < n:
                    voxel_map[CX + RX][CZ + RZ][CY + RY] = 1

    # Рисуем место для боковых сторон, соединяющих 2 шара
    for RZ in range(-int(R * math.sqrt(2)), 0):
        for RX in range(-R, R + 1):
            for RY in range(-R, R + 1):
                ry = math.sqrt(R**2 - RY**2)
                rx = math.sqrt(R**2 - RX**2)
                if (2 * ry)**2 - (ry + math.fabs(RX))**2 > 0 and (2 * rx)**2 - (rx + math.fabs(RY))**2 > 0:
                    if int(math.sqrt((2 * ry)**2 - (ry + math.fabs(RX))**2)) >= math.fabs(RZ) and int(math.sqrt((2 * rx)**2 - (rx + math.fabs(RY))**2)) >= math.fabs(RZ) and 0 <= CX + RX < n and 0 <= CY + RY < n and 0 <= CZ + RZ < n:
                        voxel_map[CX + RX][CZ + RZ][CY + RY] = 1

    # Рисуем второй шар заключительный
    CZ -= R

    R = int(2 * R - R * math.sqrt(2))
    for RZ in range(-R, 0):
        for RX in range(-R, R + 1):
            for RY in range(-R, R + 1):
                if math.sqrt(RX**2 + RY**2) <= math.sqrt(R**2 - RZ**2) and 0 <= CX + RX < n and 0 <= CY + RY < n and 0 <= CZ + RZ < n:
                    voxel_map[CX + RX][CZ + RZ][CY + RY] = 1

    vox = Vox.from_dense(voxel_map)
    VoxWriter('test.vox', vox).write()

if __name__ == '__main__':
    main()
