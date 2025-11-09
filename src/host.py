import pygame
import socket
import threading

HOST_IP = "0.0.0.0"
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST_IP, PORT))
server.listen(1)
print("Waiting for player...")
conn, addr = server.accept()
print("Connected from:", addr)

p1_x, p1_y = 200, 200
p2_x, p2_y = 400, 200
speed = 4

# Movement state for player 2
p2_up = p2_down = p2_left = p2_right = 0

def receive_client():
    global p2_up, p2_down, p2_left, p2_right
    buffer = ""
    while True:
        data = conn.recv(1024).decode()
        if not data:
            break

        buffer += data

        # Process complete messages separated by newline
        while "\n" in buffer:
            message, buffer = buffer.split("\n", 1)
            parts = message.split(",")

            # Ignore malformed messages
            if len(parts) != 4:
                continue

            p2_up, p2_down, p2_left, p2_right = map(int, parts)


threading.Thread(target=receive_client, daemon=True).start()

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]: p1_y -= speed
    if keys[pygame.K_s]: p1_y += speed
    if keys[pygame.K_a]: p1_x -= speed
    if keys[pygame.K_d]: p1_x += speed

    # Move player 2 every frame (smooth!)
    if p2_up: p2_y -= speed
    if p2_down: p2_y += speed
    if p2_left: p2_x -= speed
    if p2_right: p2_x += speed

    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 0, 0), (p1_x, p1_y), 20)
    pygame.draw.circle(screen, (0, 0, 255), (p2_x, p2_y), 20)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
conn.close()
