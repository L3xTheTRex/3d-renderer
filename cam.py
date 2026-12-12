import tri
import scr
import math

class Camera:
    def __init__(self, pos, angle, fov, speed = 1):
        self.pos = pos
        self.angle = angle
        self.fov = fov
        self.speed = speed

    # def render(self, other_objs):
    #     result = []
    #     for other_obj in other_objs:
    #         obj_pt = other_obj[0] - self.pos[0], other_obj[1] - self.pos[1], other_obj[2] - self.pos[2]
    #         horz_line = tri.coord_to_vector((other_obj[0] - self.pos[0], other_obj[1] - self.pos[1]))
    #         vert_line = tri.coord_to_vector((math.cos(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0], other_obj[2] - self.pos[2]))
    #         yhorz_line = tri.coord_to_vector((obj_pt[0], obj_pt[2]))
    #         yvert_line = tri.coord_to_vector((yhorz_line[0], obj_pt[1]))
    #         cam_horz_line = horz_line[0], self.angle[0]
    #         cam_vert_line = vert_line[0], self.angle[1]  #shouldn't be vert_line[0], should be a bit less
    #
    #         #combining cam_horz and cam_vert into cam_pt
    #         cam_pt = tuple(list(tri.vector_to_coord(cam_horz_line)) + [tri.vector_to_coord(cam_vert_line)[1]])
    #         pt_dif = obj_pt[0] - cam_pt[0], obj_pt[1] - cam_pt[1], obj_pt[2] - cam_pt[2]
    #         pt_dist = math.sqrt(pt_dif[0]**2 + pt_dif[1]**2 + pt_dif[2]**2)
    #         perp = 1
    #         if self.angle[1] > vert_line[1]:
    #             perp = -1
    #         horz = 1
    #         if self.angle[0] > horz_line[1]:
    #             horz = -1
    #
    #         dif_vert_line = math.cos(math.radians(self.angle[1])) * pt_dif[2], self.angle[1] - 90 * perp
    #
    #         dif_vert_coords = tri.vector_to_coord(dif_vert_line)
    #         ref_pt_offset = tri.vector_to_coord((dif_vert_coords[0], self.angle[0]))
    #         ref_pt = obj_pt[0] + ref_pt_offset[0], obj_pt[1] + ref_pt_offset[1], cam_pt[2]
    #         ref_cam_pt_horz_dif = ref_pt[0] - cam_pt[0], ref_pt[1] - cam_pt[1]
    #         dif_horz_line = tri.coord_to_vector(ref_cam_pt_horz_dif)
    #
    #         distance = vert_line[0]
    #         horz_angle = math.degrees(math.atan(dif_horz_line[0] / cam_vert_line[0])) # technically incorrect, final answer should be determined from (ref_pt, cam_pt, (0,0,0)) and (ref_pt, obj_pt, (0,0,0)) triangle
    #         vert_angle = math.degrees(math.atan(dif_vert_line[0] / cam_vert_line[0]))
    #
    #         horz_angle = tri.coord_to_vector((cam_vert_line[0], dif_horz_line[0]))[
    #             1]  # technically incorrect, final answer should be determined from (ref_pt, cam_pt, (0,0,0)) and (ref_pt, obj_pt, (0,0,0)) triangle
    #         vert_angle = tri.coord_to_vector((cam_vert_line[0], dif_vert_line[0]))[1]
    #         if horz_angle > 180:
    #             horz_angle -= 360
    #         if vert_angle > 180:
    #             vert_angle -= 360
    #         if dif_horz_line[1] < self.angle[0]:
    #             horz_angle*=-1
    #         if dif_vert_line[1] < self.angle[1]:
    #             vert_angle*=-1
    #
    #         # dif_angle = self.angle[0] - horz_line[1]
    #         # cam_horz_lines = math.cos(math.radians(dif_angle)) * horz_line[0], -math.sin(math.radians(dif_angle)) * horz_line[0]
    #         # # test_vert_line = tri.coord_to_vector((other_obj[0] - self.pos[0], other_obj[2] - self.pos[2]))
    #         # # test_horz_line = tri.coord_to_vector((test_vert_line[0], other_obj[1] - self.pos[1]))
    #         # test_vert_line = tri.coord_to_vector((cam_horz_lines[0], other_obj[2] - self.pos[2]))
    #         # test_horz_line = tri.coord_to_vector((test_vert_line[0], cam_horz_lines[1]))
    #         # horz_line = horz_line[0], horz_line[1] / (other_obj[2] - self.pos[2]) * vert_line[0]
    #         # horz_line = vert_line[0], math.radians((math.vert_line[0] / (other_obj[1] - self.pos[1])))
    #         # horz_line = tri.coord_to_vector(
    #         #     (math.cos(math.radians(abs(self.angle[0] - vert_line[1]))) * vert_line[0], other_obj[2] - self.pos[2]))
    #         # print((1 / math.cos(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0], other_obj[2] - self.pos[2]))
    #         # if (horz_line[1] < self.fov or horz_line[1] > 360 - self.fov) and (vert_line[1] < self.fov or vert_line[1] > 360 - self.fov)
    #         # print("unmodified: ", horz_line[1])
    #         # horz_line = tri.coord_to_vector((math.cos(self.angle[1]) * math.cos(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0], math.sin(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0]))
    #         # horz_line = horz_line[0], horz_line[1] - self.angle[0]
    #         # print(horz_line[1])
    #
    #         # print("modified: ", horz_line[1])
    #
    #         # print(horz_line)
    #
    #
    #         # print(vert_line[1])
    #         # if abs(vert_line[1]) <= self.fov / 2: # I think this line causes the bug
    #
    #         # if vert_line[1] >= 180:
    #         #     vert_line = vert_line[0], vert_line[1] - 360
    #         # elif vert_line[1] < -180:
    #         #     vert_line = vert_line[0], vert_line[1] + 360
    #         # print(vert_line)
    #         # vert_line = vert_line[0], vert_line[1] + self.fov / 2
    #         # horz_line = horz_line[0], horz_line[1] + self.fov / 2
    #         # if horz_line[1] >= 180:
    #         #     # print("fix")
    #         #     horz_line = horz_line[0], horz_line[1] - 360
    #         # elif horz_line[1] < -180:
    #         #     horz_line = horz_line[0], horz_line[1] + 360
    #         # if vert_line[1] >= 180:
    #         #     vert_line = vert_line[0], vert_line[1] - 360
    #         # elif vert_line[1] < -180:
    #         #     vert_line = vert_line[0], vert_line[1] + 360
    #             # print("corrected to" + str(vert_line[1]))
    #         obj = (scr.size[0] - horz_angle * scr.size[0] / self.fov , scr.size[1] - vert_angle * scr.size[1] / self.fov, other_obj[3], distance)
    #         if not (scr.size[0] > obj[0] > 0 and scr.size[1]> obj[1] > 0):
    #             # print("outlier: " + str((obj[0], obj[1])) + ", horz_line used: " + str(temp_horz_line) + ", vert_line output: " + str(vert_line))
    #             print("outlier: " + str((obj[0], obj[1])) + ", cam angle: " + str(self.angle))
    #         result.append(obj)
    #         result.append((horz_angle * scr.size[0] / self.fov + scr.size[0]/2, vert_angle * scr.size[1] / self.fov + scr.size[1]/2, (0,127, 0), distance))
    #         # print((scr.size[0] - horz_line[1] * scr.size[0] / self.fov , scr.size[1] - vert_line[1] * scr.size[1] / self.fov))
    #         # if self.pos[0] >= 15 and self.pos[0]<=20:
    #         #     print(horz_line[1], vert_line[1])
    #     return result
    def render(self, other_objs):
        result = []
        for other_obj in other_objs:
            # print("pos", other_obj)
            horz_line = tri.coord_to_vector((other_obj[0] - self.pos[0], other_obj[1] - self.pos[1]))
            # print("horz_line", horz_line)
            vert_plane = (math.cos(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0], other_obj[2] - self.pos[2])
            # print("plane", vert_plane)
            # vert_cam_line = coord_to_vector()
            # if horz_line[1] >= 180:
            #     # print("fix")
            #     horz_line = horz_line[0], horz_line[1] - 360
            # print(horz_line)
            temp_horz_line = horz_line
            vert_line = tri.coord_to_vector((math.cos(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0], other_obj[2] - self.pos[2]))

            dif_angle = self.angle[0] - horz_line[1]
            cam_horz_lines = math.cos(math.radians(dif_angle)) * horz_line[0], -math.sin(math.radians(dif_angle)) * horz_line[0]
            # test_vert_line = tri.coord_to_vector((other_obj[0] - self.pos[0], other_obj[2] - self.pos[2]))
            # test_horz_line = tri.coord_to_vector((test_vert_line[0], other_obj[1] - self.pos[1]))
            test_vert_line = tri.coord_to_vector((cam_horz_lines[0], other_obj[2] - self.pos[2]))
            test_horz_line = tri.coord_to_vector((test_vert_line[0], cam_horz_lines[1]))
            horz_line = test_horz_line
            # horz_line = vert_line[0], math.radians((math.vert_line[0] / (other_obj[1] - self.pos[1])))
            # horz_line = tri.coord_to_vector(
            #     (math.cos(math.radians(abs(self.angle[0] - vert_line[1]))) * vert_line[0], other_obj[2] - self.pos[2]))
            print("line", vert_line)
            # print((1 / math.cos(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0], other_obj[2] - self.pos[2]))
            # if (horz_line[1] < self.fov or horz_line[1] > 360 - self.fov) and (vert_line[1] < self.fov or vert_line[1] > 360 - self.fov)
            # print("unmodified: ", horz_line[1])
            # horz_line = tri.coord_to_vector((math.cos(self.angle[1]) * math.cos(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0], math.sin(math.radians(abs(self.angle[0] - horz_line[1]))) * horz_line[0]))
            # horz_line = horz_line[0], horz_line[1] - self.angle[0]
            # print(horz_line[1])

            # print("modified: ", horz_line[1])

            # print(horz_line)


            # print(vert_line[1])
            vert_line = vert_line[0], vert_line[1] - self.angle[1]

            # print(vert_line[1])
            # if abs(vert_line[1]) <= self.fov / 2: # I think this line causes the bug

            # if vert_line[1] >= 180:
            #     vert_line = vert_line[0], vert_line[1] - 360
            # elif vert_line[1] < -180:
            #     vert_line = vert_line[0], vert_line[1] + 360
            # print(vert_line)
            vert_line = vert_line[0], vert_line[1] + self.fov / 2
            horz_line = horz_line[0], horz_line[1] + self.fov / 2
            if horz_line[1] >= 180:
                # print("fix")
                horz_line = horz_line[0], horz_line[1] - 360
            elif horz_line[1] < -180:
                horz_line = horz_line[0], horz_line[1] + 360
            if vert_line[1] >= 180:
                vert_line = vert_line[0], vert_line[1] - 360
            elif vert_line[1] < -180:
                vert_line = vert_line[0], vert_line[1] + 360
                # print("corrected to" + str(vert_line[1]))
            obj = (scr.size[0] - horz_line[1] * scr.size[0] / self.fov , scr.size[1] - vert_line[1] * scr.size[1] / self.fov, other_obj[3])
            if not (obj[0] < scr.size[0] and obj[0] > 0 and obj[1] < scr.size[1] and obj[1] > 0):
                # print("outlier: " + str((obj[0], obj[1])) + ", horz_line used: " + str(temp_horz_line) + ", vert_line output: " + str(vert_line))
                print("outlier: " + str((obj[0], obj[1])) + ", cam angle: " + str(self.angle))
            result.append((scr.size[0] - horz_line[1] * scr.size[0] / self.fov , scr.size[1] - vert_line[1] * scr.size[1] / self.fov, other_obj[3], math.sqrt((other_obj[0] - self.pos[0])**2 + (other_obj[1] - self.pos[1])**2 + (other_obj[2] - self.pos[2])**2)))
            # print((scr.size[0] - horz_line[1] * scr.size[0] / self.fov , scr.size[1] - vert_line[1] * scr.size[1] / self.fov))
            # if self.pos[0] >= 15 and self.pos[0]<=20:
            #     print(horz_line[1], vert_line[1])
        return result


cameras = [Camera((-1, 0, 0), (0, 0), 45), Camera((0, 21, 0), (90, 0), 45), Camera((21, 0, 0), (180, 0), 45), Camera((0, -1, 0), (270, 0), 45)]
r = 50
rotating_camera = Camera((-r, 0, 30), (0, -45), 45)
# camera = Camera((19, -23, 0), (130, 0), 180)
# camera = Camera((0, 21, 0), (270, 0), 180)
camera = Camera((-30, 0, 0.1), (0, 0), 90)
# camera.speed =
# camera = Camera((0, 10, 0), (90, 0), 45)
# camera = Camera((10, 0, 0), (180, 0), 45)
# camera = Camera((-1, 0, 0), (270, 0), 45)