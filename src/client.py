import socket
import pygame
import sys

HOST_IP = "100.64.7.234"
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST_IP, PORT))
print("Connected to host!")

pygame.init()
screen = pygame.display.set_mode((300, 200))
font = pygame.font.SysFont(None, 30)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Send movement state each frame
    msg = f"{int(keys[pygame.K_UP])},{int(keys[pygame.K_DOWN])},{int(keys[pygame.K_LEFT])},{int(keys[pygame.K_RIGHT])}"
    client.send((msg + "\n").encode())


    screen.fill((20, 20, 20))
    screen.blit(font.render("Use Arrow Keys", True, (200, 200, 200)), (60, 80))
    pygame.display.flip()

pygame.quit()
client.close()
sys.exit()
