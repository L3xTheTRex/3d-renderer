import pygame
# from pygame import K_QUOTE

import cam
import inp
import obj
import tri
import scr
import var
from sort import merge_sort_complex

# from var import current_cam

clock = pygame.time.Clock()

# print(cam.camera.render(obj.objs))
# print(obj.objs)
pygame.init()
font = pygame.font.Font()
pygame.mouse.set_visible(False)

while var.game:
    cam.r = 50
    var.tick += 1
    if var.tick >= var.timer:
        # print(current_cam)
        var.tick = 0
        if var.current_cam >= 3:
            var.current_cam = -1
        var.current_cam += 1
        cam.rotating_camera.angle = cam.rotating_camera.angle[0] + 2, cam.rotating_camera.angle[1]
        # cam.r += 1
        horizontal_pos = tri.vector_to_coord((cam.r, cam.rotating_camera.angle[0]))
        cam.rotating_camera.pos = - horizontal_pos[0] + 9, - horizontal_pos[1] + 9, cam.rotating_camera.pos[2]
        # print(cam.rotating_camera.angle[0])
        # print(cam.rotating_camera.pos[0], cam.rotating_camera.pos[1])
    # obj.objs[0] = obj.cube(cam.rotating_camera.pos, 4, (0,0,255))
    for event in pygame.event.get():
        if inp.get_game_end(event):
            var.game = False
        if event.type == pygame.KEYDOWN:
            if pygame.key.get_pressed()[pygame.K_q]:
                var.game = False
    inp.wasd()
    inp.mouse()
    clock.tick(30)
    scr.screen.fill((255, 255, 255))
    # rendered_objs = cam.cameras[var.current_cam].render(obj.objs)
    # rendered_objs = cam.rotating_camera.render(obj.objs)

    # raw_points = []
    # for sprite in obj.objs:
    #     for face in sprite:
    #         for point in face:
    #             raw_points.append(point)
    # print("raw_points", raw_points)
    # c = (255,0,0)
    # raw_points = [(0,0,0, c), (1,0,1, c), (0,0,1, c)]
    # total_p = [0,0,0]
    # axis = [(total_p[0], total_p[1], total_p[2], (255, 0, 0))]
    #
    # for p in raw_points:
    #     for dim in range(3):
    #         total_p[dim] += p[dim]
    # for dim in range(3):
    #     total_p[dim] = abs(total_p[dim])
    # horz_coord = total_p[0], total_p[1]
    # horz_vect = tri.coord_to_vector(horz_coord)
    # vert_coord = horz_vect[0], total_p[2]
    # vert_vect = tri.coord_to_vector(vert_coord)
    # horz_vect = horz_vect[0], horz_vect[1] + 90
    # vert_vect = vert_vect[0], vert_vect[1] + 90
    # temp = tri.vector_to_coord(horz_coord)
    # coord = temp[0], temp[1], tri.vector_to_coord(vert_vect)[1]
    #
    #
    # # end = (total_p[2], total_p[0], total_p[1], (255, 0, 0))
    # end = coord[0],coord[1],coord[2], (255,0,0)
    # axis.append(end)
    # end = end[0], end[1], end[2] + 0.0000001, end[3]
    # axis.append(end)



    # break
    rendered_sprites = []
    for sprite in obj.objs:
        sprite_list = []
        for face in sprite:
            sprite_list.append(cam.camera.render(face))
        print(sprite_list)
        print(sprite_list[0][0][3])
        print("-"*30)
        rendered_sprites.append([sprite_list[0][0][3], sprite_list])
    sorted_rend_sprites = merge_sort_complex(rendered_sprites, 0)
    print(sorted_rend_sprites)
    for sorted in sorted_rend_sprites:
        print(sorted)
    rendered_polys = []
    print("BEGIN READING")
    for i in range(len(sorted_rend_sprites)):
        # print("raw", raw_points)
        print(">"*80)
        for face in sorted_rend_sprites[-1-i][1]:
            print(face)
            rendered_polys += face
        print("^" * 80)
        scr.display_polys(rendered_polys, 4)
        rendered_polys = []
    print("END OF READING")


    # rendered_objs = cam.camera.render(obj.objs)
    # scr.display_polys(rendered_objs, 4)
    # scr.screen.fill((125, 125, 125))
    # scr.display_objs(rendered_objs)
    angle_display = font.render(str(cam.rotating_camera.pos), False, (0,0,255))
    scr.screen.blit(angle_display, (2,2))
    pygame.draw.circle(scr.screen, (255,0,0), (-cam.camera.angle[0]/360 * scr.size[0] + scr.size[0], -cam.camera.angle[1]/360 * scr.size[1] + scr.size[1]/2), 3)
    pygame.display.update()
# print(cam.camera.pos)
# print(cam.camera.angle)