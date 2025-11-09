import pygame
import socket
import threading

HOST_IP = "0.0.0.0"
PORT = 5555

# Start server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST_IP, PORT))
server.listen(1)
print("Waiting for player to join...")
conn, addr = server.accept()
print("Player connected from:", addr)

# Initial positions
p1_x, p1_y = 200, 200   # host player circle
p2_x, p2_y = 400, 200   # joining player circle
speed = 4

# Listen for remote player's movement
def receive_client():
    global p2_x, p2_y
    while True:
        data = conn.recv(1024).decode()
        if not data:
            break

        if data == "UP": p2_y -= speed
        elif data == "DOWN": p2_y += speed
        elif data == "LEFT": p2_x -= speed
        elif data == "RIGHT": p2_x += speed

recv_thread = threading.Thread(target=receive_client, daemon=True)
recv_thread.start()

# Pygame window
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Host controls with WASD
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]: p1_y -= speed
    if keys[pygame.K_s]: p1_y += speed
    if keys[pygame.K_a]: p1_x -= speed
    if keys[pygame.K_d]: p1_x += speed

    # Draw everything
    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 0, 0), (p1_x, p1_y), 20)  # host player
    pygame.draw.circle(screen, (0, 0, 255), (p2_x, p2_y), 20)  # remote player
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
conn.close()
