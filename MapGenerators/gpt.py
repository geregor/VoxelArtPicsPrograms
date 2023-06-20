import struct

# Создание воксельного объекта
voxel_data = [
    [(0, 0, 0), (1, 0, 0), (0, 1, 0)],
    [(0, 0, 1), (1, 1, 0), (0, 1, 1)],
    [(0, 0, 1), (1, 0, 1), (0, 1, 1)]
]

# Размеры воксельного объекта
size_x = 5
size_y = 5
size_z = 5

# Запись заголовка файла .vox
header = struct.pack('<4s', b'VOX ')
version = struct.pack('<i', 150)
main_chunk = struct.pack('<4s', b'MAIN')
size_chunk = struct.pack('<4s', b'SIZE')
xyzi_chunk = struct.pack('<4s', b'XYZI')
content_size = struct.pack('<i', 4 + 4 + 12 + (size_x * size_y * size_z * 4))
child_chunk_size = struct.pack('<i', 12 + (size_x * size_y * size_z * 4))
voxels_count = struct.pack('<i', size_x * size_y * size_z)

# Сохранение данных в файл .vox
with open('my_object.vox', 'wb') as f:
    f.write(header)
    f.write(version)
    f.write(main_chunk)
    f.write(content_size)
    f.write(size_chunk)
    f.write(struct.pack('<iii', size_x, size_y, size_z))
    f.write(xyzi_chunk)
    f.write(child_chunk_size)
    f.write(voxels_count)

    # Запись данных вокселей
    for x in range(size_x):
        for y in range(size_y):
            for z in range(size_z):
                color = voxel_data[x][y][z]
                f.write(struct.pack('<BBBB', x, y, z, color))