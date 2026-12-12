import pygame, math
import cam, sort


pygame.init()

size = 800, 800
screen = pygame.display.set_mode(size)

def set_screen_size(size):
    global screen
    screen = pygame.display.set_mode(size)


def display_objs(objs):
    for obj in objs:
        pygame.draw.circle(screen, obj[2], (obj[0], obj[1]), 2)

def display_polys(points, interval = 3):
    index = 0
    length = len(points)
    # print(points)
    # color = points[0][2]


    num_of_faces = math.ceil(length / interval)
    polygons = []
    poly_index = 0
    furthest_list = [None] * num_of_faces

    for index in range(num_of_faces):
        polarity = 0
        poly = [None] * interval
        for pindex in range(interval):
            poly[pindex] = points[index * interval + pindex]
        # for pindex in range(interval - 1):
        if poly[0][0] < poly[2][0]:
            polarity += 1


        if int(polarity) % 2 == 1:
            polygons.append(poly)
    if not polygons is None:
        print(polygons)
        for polygon in polygons:
            color = polygon[0][2]
            p = [None] * interval
            for pindex in range(interval):
                p[pindex] = polygon[pindex][0], polygon[pindex][1]

            print(p)
            pygame.draw.polygon(screen, color, p)
    # while index < length:
    #     furthest = 0
    #     for pindex in range(interval):
    #         ref = points[index + pindex]
    #         print("bonkers", index + pindex)
    #         poly[pindex] = ref[0], ref[1]
    #         print("37", ref[3])
    #         print("38", furthest)
    #         if ref[3] > furthest:
    #             furthest = ref[3]
    #     print("38", poly_index)
    #     furthest_list[poly_index] = furthest
    #
    #
    #     print(furthest)
    #     print(furthest_list)
    #     polygons[poly_index] = (furthest, poly, points[index][2])
    #     print(poly)
    #     print(polygons)
    #     poly_index += 1
    #     index += interval
    # print("-----READ-------")
    # print(polygons)
    # for polygon in polygons:
    #     print(polygon)
    # polygons = sort.merge_sort_complex(polygons)

    # print(polygons)
    # for i in range(num_of_faces):
    #     print("ran")
    #     polygon_group = polygons[num_of_faces - i - 1]
    #     color = polygon_group[2]
    #     pygame.draw.polygon(screen, color, polygon_group[1])

        # print(poly)
        # pygame.draw.polygon(screen, color, poly, 1)
        # index += interval


    # while index < length:
    #     for pindex in range(interval):
    #         poly[pindex] = points[index + pindex][0], points[index + pindex][1]
    #     print(poly)
    #     pygame.draw.polygon(screen, color, poly, 1)
    #     index += interval

