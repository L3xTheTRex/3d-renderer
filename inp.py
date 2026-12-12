import pygame
import cam
import tri
import scr

player_v = [0.0]*3
ice_acc = 0.01

def get_game_end(event):
    if event.type == pygame.QUIT:
        return True
    return False

def wasd():

    if pygame.key.get_pressed()[pygame.K_w]:
        print("w")
        cam.r -= 1
        # if pygame.key == pygame.K_w:
        cam.camera.pos = cam.camera.pos[0] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0]))[0], cam.camera.pos[1] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0]))[1], cam.camera.pos[2] + 0
        print(tri.vector_to_coord((cam.camera.speed, cam.camera.angle[1]))[0])
    if pygame.key.get_pressed()[pygame.K_a]:
        cam.camera.pos = cam.camera.pos[0] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0] + 90))[0], \
                         cam.camera.pos[1] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0] + 90))[1], \
                         cam.camera.pos[2]
    if pygame.key.get_pressed()[pygame.K_s]:
        cam.r += 1
        cam.camera.pos = cam.camera.pos[0] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0] + 180))[0], \
                         cam.camera.pos[1] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0] + 180))[1], \
                         cam.camera.pos[2]
    if pygame.key.get_pressed()[pygame.K_d]:
        cam.camera.pos = cam.camera.pos[0] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0] + 270))[0], \
                         cam.camera.pos[1] + tri.vector_to_coord((cam.camera.speed, cam.camera.angle[0] + 270))[1], \
                         cam.camera.pos[2]
    if pygame.key.get_pressed()[pygame.K_SPACE]:
        cam.camera.pos = cam.camera.pos[0], cam.camera.pos[1], cam.camera.pos[2] + cam.camera.speed
    if pygame.key.get_pressed()[pygame.K_LSHIFT]:
        cam.camera.pos = cam.camera.pos[0], cam.camera.pos[1], cam.camera.pos[2] - cam.camera.speed
def wasd_ice():
    global player_v
    if pygame.key.get_pressed()[pygame.K_w]:
        print("w")
        cam.r -= 1
        # if pygame.key == pygame.K_w:
        player_v = player_v[0] + tri.vector_to_coord((ice_acc, cam.camera.angle[0]))[0], \
                         player_v[1] + tri.vector_to_coord((ice_acc, cam.camera.angle[0]))[1], \
                         player_v[2] + 0
        print(tri.vector_to_coord((ice_acc, cam.camera.angle[1]))[0])
    if pygame.key.get_pressed()[pygame.K_a]:
        player_v = player_v[0] + tri.vector_to_coord((ice_acc, cam.camera.angle[0] + 90))[0], \
                         player_v[1] + tri.vector_to_coord((ice_acc, cam.camera.angle[0] + 90))[1], \
            player_v[2]
    if pygame.key.get_pressed()[pygame.K_s]:
        cam.r += 1
        player_v = player_v[0] + tri.vector_to_coord((ice_acc, cam.camera.angle[0] + 180))[0], \
                         player_v[1] + tri.vector_to_coord((ice_acc, cam.camera.angle[0] + 180))[1], \
            player_v[2]
    if pygame.key.get_pressed()[pygame.K_d]:
        player_v = player_v[0] + tri.vector_to_coord((ice_acc, cam.camera.angle[0] + 270))[0], \
                         player_v[1] + tri.vector_to_coord((ice_acc, cam.camera.angle[0] + 270))[1], \
            player_v[2]
    if pygame.key.get_pressed()[pygame.K_SPACE]:
        player_v = player_v[0], player_v[1], player_v[2] + ice_acc
    if pygame.key.get_pressed()[pygame.K_c]:
        player_v = player_v[0], player_v[1], player_v[2] - ice_acc
    cam.camera.pos = cam.camera.pos[0] + player_v[0], cam.camera.pos[1] + player_v[1], cam.camera.pos[2] + player_v[2]

prev_mouse_pos = 400, 400
pygame.mouse.set_pos((400, 400))
def mouse():
    global prev_mouse_pos
    xi, yi = prev_mouse_pos
    xf, yf = pygame.mouse.get_pos()
    rel = xf - xi, yf - yi
    change = rel[0] / scr.size[0] * 720, rel[1] / scr.size[1] * 360
    # cam.camera.angle = -pygame.mouse.get_pos()[0] / scr.size[0] * 360 + 180, -pygame.mouse.get_pos()[1] / scr.size[1] * 360 + 180
    cam.camera.angle = cam.camera.angle[0] - change[0], cam.camera.angle[1] - change[1]
    x = cam.camera.angle[0]
    x = (x)%360
    y = cam.camera.angle[1]
    y = (y + 90)%180 - 90
    cam.camera.angle = x, y

    prev_mouse_pos = 400, 400
    pygame.mouse.set_pos((400, 400))

