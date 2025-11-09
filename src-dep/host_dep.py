import pygame
import socket
import threading

HOST_IP = "0.0.0.0"
PORT = 5555

# UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST_IP, PORT))
print("Waiting for player...")

client_addr = None  # Will store the client's address when first message arrives

p1_x, p1_y = 200, 200
p2_x, p2_y = 400, 200
speed = 4

# Movement state for player 2
p2_up = p2_down = p2_left = p2_right = 0

def receive_client():
    global p2_up, p2_down, p2_left, p2_right, client_addr
    while True:
        data, addr = server.recvfrom(1024)
        data = data.decode()
        if client_addr is None:
            client_addr = addr
            print("Connected from:", client_addr)

        buffer = data
        while "\n" in buffer:
            message, buffer = buffer.split("\n", 1)
            parts = message.split(",")

            if len(parts) != 4:
                continue

            p2_up, p2_down, p2_left, p2_right = map(int, parts)

# Start receiving client messages in a separate thread
threading.Thread(target=receive_client, daemon=True).start()

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player 1 controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]: p1_y -= speed
    if keys[pygame.K_s]: p1_y += speed
    if keys[pygame.K_a]: p1_x -= speed
    if keys[pygame.K_d]: p1_x += speed

    # Move player 2
    if p2_up: p2_y -= speed
    if p2_down: p2_y += speed
    if p2_left: p2_x -= speed
    if p2_right: p2_x += speed

    # Send player 1 position to client
    if client_addr:
        msg = f"{p1_x},{p1_y}\n"
        server.sendto(msg.encode(), client_addr)

    # Draw players
    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 0, 0), (p1_x, p1_y), 20)
    pygame.draw.circle(screen, (0, 0, 255), (p2_x, p2_y), 20)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
server.close()
