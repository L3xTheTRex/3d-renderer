# objs = [None]*1000
# # objs = [None] * 8000
# # print(objs)
import random
# x = 0
# y = 0
# z = 0
# spacing = 2
# color = (0, 0, 0)
# for index in range(int(len(objs))):
#
#     # color = random.randint(0, 255), random.randint(0, 255), random.randint(0, 255),
#     # if random.randint(0,1):
#     #     color = (255, 0, 0)
#     # else:
#     #     color = (0, 0, 255)
#     objs[index] = x, y, z, color
#     x += spacing
#     if x >= 20:
#         x = 0
#         y += spacing
#     if y >= 20:
#         y = 0
#         z += spacing
# objs = [(10,10,0,(0,0,0))]
# x = 0
# y = 0
# z = 0
# color = (127, 0, 0)
# for index in range(int(len(objs)/2)):
#     objs[index + 8000] = x + 40, y + 40, z + 40, color
#     x += 1
#     if x >= 20:
#         x = 0
#         y += 1
#     if y >= 20:
#         y = 0
#         z += 1

# def cube(pos, size, color = (0,0,0)):
#     px, py, pz = pos
#     x = 0
#     y = 0
#     z = 0
#     result = [None] * 8
#
#     for index in range(8):
#         result[index] = x + px, y + py, z + pz, color
#         x += size
#         if x > size:
#             x = 0
#             y += size
#         if y > size:
#             y = 0
#             z += size
#
#
#
#     return result
# def calc_facing(points, polarity):
#     avgp = [0,0,0]
#     for p in points:
#         for dimension in range(3):
#             avgp[dimension] += p[dimension]
#     for d in range(3):
#         avgp[d] /= len(points)
#
#     directions = [[0, 0], [0, 0]]
#     directions[0]



def cube(pos, size, color = (0,0,0)):
    pos = list(pos)
    s = size
    result = []
    px = 0
    py = 0
    pz = 0
    rect = [[px, py, pz, color], [px + s, py, pz, color], [px + s, py + s, pz, color], [px, py + s, pz, color]]
    for side_pair in range(3):
        result.append(rect)
        new_rect = [None] * 4
        for pi in range(4):
            p = rect[pi]
            new_rect[pi] = [p[2], p[0], p[1], p[3]]
            for dimension in range(3):
                rect[pi][dimension] += pos[dimension]
        rect = new_rect
    pz += s
    rect = [[px, py, pz, color], [px + s, py, pz, color], [px + s, py + s, pz, color], [px, py + s, pz, color]]
    for side_pair in range(3):
        result.append(rect)
        new_rect = [None] * 4
        for pi in range(4):
            p = rect[pi]
            new_rect[pi] = [p[2], p[0], p[1], p[3]]
            for dimension in range(3):
                rect[pi][dimension] += pos[dimension]
        rect = new_rect
        pz += s
    return result

print(cube((0,0,0),1))
print(len(cube((0,0,0),1)))


num_of_cb = 5
setup = [None] * num_of_cb
for cb in range(num_of_cb):
    setup[cb] = cube((random.randint(-10,10), random.randint(-10,10), (random.randint(-10,10))), 3)
print(setup)
length = len(setup) * 24
face_colors = [(255,0,0), (0,255,0), (0,0,255), (255,255,0), (0,255,255), (255,0,255)]
for cube_index in range(num_of_cb):
    for face_index in range(6):
        for point_index in range(4):
            setup[cube_index][face_index][point_index][3] = face_colors[face_index]
objs = setup #not a deepcopy

print(objs)
for cube_index in range(len(objs)):
    for face_index in range(3):
        temp = objs[cube_index][face_index * 2 + 1][0]
        objs[cube_index][face_index * 2+1][0] = objs[cube_index][face_index * 2 + 1][2]
        objs[cube_index][face_index * 2+1][2] = temp
print(objs)


#
# objs = cube((-2, -2, -2), 4)
#
# objs[0][0][3] = (255,0,0)
# objs[1][0][3] = (0,255,0)
# objs[2][0][3] = (0,0,255)
# objs[3][0][3] = (255,255,0)
# objs[4][0][3] = (0,255,255)
# objs[5][0][3] = (255,0,255)
# objs.append(cube((-3,-3,-3), 6, (255,255,0)))
#
# objs = []
# for temp in temp_objs:
#     for obj in temp:
#         objs.append(obj)
print(len(objs))
print(objs)
# class Point:
#     def __init__(self):
# objs = [(0,0,0)]

# [[[(255, 0, 0), [9, 7, 1, (0, 0, 0)], [9, 11, 1, (0, 0, 0)], [5, 11, 1, (0, 0, 0)]], [(0, 255, 0), [5, 11, 1, (0, 0, 0)], [5, 11, 5, (0, 0, 0)], [5, 7, 5, (0, 0, 0)]], [(0, 0, 255), [5, 7, 5, (0, 0, 0)], [9, 7, 5, (0, 0, 0)], [9, 7, 1, (0, 0, 0)]], [(255, 255, 0), [9, 7, 5, (0, 0, 0)], [9, 11, 5, (0, 0, 0)], [5, 11, 5, (0, 0, 0)]], [(0, 255, 255), [9, 11, 1, (0, 0, 0)], [9, 11, 5, (0, 0, 0)], [9, 7, 5, (0, 0, 0)]], [(255, 0, 255), [5, 11, 5, (0, 0, 0)], [9, 11, 5, (0, 0, 0)], [9, 11, 1, (0, 0, 0)]]], [[(255, 0, 0), [11, 5, 5, (0, 0, 0)], [11, 9, 5, (0, 0, 0)], [7, 9, 5, (0, 0, 0)]], [(0, 255, 0), [7, 9, 5, (0, 0, 0)], [7, 9, 9, (0, 0, 0)], [7, 5, 9, (0, 0, 0)]], [(0, 0, 255), [7, 5, 9, (0, 0, 0)], [11, 5, 9, (0, 0, 0)], [11, 5, 5, (0, 0, 0)]], [(255, 255, 0), [11, 5, 9, (0, 0, 0)], [11, 9, 9, (0, 0, 0)], [7, 9, 9, (0, 0, 0)]], [(0, 255, 255), [11, 9, 5, (0, 0, 0)], [11, 9, 9, (0, 0, 0)], [11, 5, 9, (0, 0, 0)]], [(255, 0, 255), [7, 9, 9, (0, 0, 0)], [11, 9, 9, (0, 0, 0)], [11, 9, 5, (0, 0, 0)]]], [[(255, 0, 0), [9, 5, 0, (0, 0, 0)], [9, 9, 0, (0, 0, 0)], [5, 9, 0, (0, 0, 0)]], [(0, 255, 0), [5, 9, 0, (0, 0, 0)], [5, 9, 4, (0, 0, 0)], [5, 5, 4, (0, 0, 0)]], [(0, 0, 255), [5, 5, 4, (0, 0, 0)], [9, 5, 4, (0, 0, 0)], [9, 5, 0, (0, 0, 0)]], [(255, 255, 0), [9, 5, 4, (0, 0, 0)], [9, 9, 4, (0, 0, 0)], [5, 9, 4, (0, 0, 0)]], [(0, 255, 255), [9, 9, 0, (0, 0, 0)], [9, 9, 4, (0, 0, 0)], [9, 5, 4, (0, 0, 0)]], [(255, 0, 255), [5, 9, 4, (0, 0, 0)], [9, 9, 4, (0, 0, 0)], [9, 9, 0, (0, 0, 0)]]], [[(255, 0, 0), [-3, 8, -7, (0, 0, 0)], [-3, 12, -7, (0, 0, 0)], [-7, 12, -7, (0, 0, 0)]], [(0, 255, 0), [-7, 12, -7, (0, 0, 0)], [-7, 12, -3, (0, 0, 0)], [-7, 8, -3, (0, 0, 0)]], [(0, 0, 255), [-7, 8, -3, (0, 0, 0)], [-3, 8, -3, (0, 0, 0)], [-3, 8, -7, (0, 0, 0)]], [(255, 255, 0), [-3, 8, -3, (0, 0, 0)], [-3, 12, -3, (0, 0, 0)], [-7, 12, -3, (0, 0, 0)]], [(0, 255, 255), [-3, 12, -7, (0, 0, 0)], [-3, 12, -3, (0, 0, 0)], [-3, 8, -3, (0, 0, 0)]], [(255, 0, 255), [-7, 12, -3, (0, 0, 0)], [-3, 12, -3, (0, 0, 0)], [-3, 12, -7, (0, 0, 0)]]], [[(255, 0, 0), [1, 6, -7, (0, 0, 0)], [1, 10, -7, (0, 0, 0)], [-3, 10, -7, (0, 0, 0)]], [(0, 255, 0), [-3, 10, -7, (0, 0, 0)], [-3, 10, -3, (0, 0, 0)], [-3, 6, -3, (0, 0, 0)]], [(0, 0, 255), [-3, 6, -3, (0, 0, 0)], [1, 6, -3, (0, 0, 0)], [1, 6, -7, (0, 0, 0)]], [(255, 255, 0), [1, 6, -3, (0, 0, 0)], [1, 10, -3, (0, 0, 0)], [-3, 10, -3, (0, 0, 0)]], [(0, 255, 255), [1, 10, -7, (0, 0, 0)], [1, 10, -3, (0, 0, 0)], [1, 6, -3, (0, 0, 0)]], [(255, 0, 255), [-3, 10, -3, (0, 0, 0)], [1, 10, -3, (0, 0, 0)], [1, 10, -7, (0, 0, 0)]]]]
