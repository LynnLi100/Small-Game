import socket
import pygame
import sys

HOST_IP = "100.64.7.234"
PORT = 5555
# 1. Store the server address as a tuple
SERVER_ADDRESS = (HOST_IP, PORT)

# state logic: update the host machine when state changes


def key_state():
    k = pygame.key.get_pressed()
    return (int(k[pygame.K_UP]), int(k[pygame.K_DOWN]),
            int(k[pygame.K_LEFT]), int(k[pygame.K_RIGHT]))


def main():
    # 2. Change to SOCK_DGRAM for UDP
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # --- NO client.connect() NEEDED ---
    # --- NO client.setsockopt() NEEDED ---

    print("Client started. Sending to host...")

    pygame.init()
    screen = pygame.display.set_mode((300, 200))
    font = pygame.font.SysFont(None, 30)
    clock = pygame.time.Clock()

    last = (-1, -1, -1, -1)  # force initial send
    running = True

    #but actually we want to manage a connection
    # 3. Simplified try/finally since we don't manage a connection
    try:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            cur = key_state()
            if cur != last:
                last = cur
                msg = f"{cur[0]},{cur[1]},{cur[2]},{cur[3]}\n"
                try:
                    # 4. Use sendto() and pass the server address
                    client.sendto(msg.encode("utf-8"), SERVER_ADDRESS)
                except OSError as e:
                    # This is less likely, but could happen (e.g., network down)
                    print(f"Send failed: {e}")

            screen.fill((20, 20, 20))
            screen.blit(font.render("Use Arrow Keys (UDP)",
                                    True, (200, 200, 200)), (60, 80))
            pygame.display.flip()
            clock.tick(60)  # cap frame rate
    finally:
        pygame.quit()
        client.close()  # Still good practice to close the socket
        sys.exit()


if __name__ == "__main__":
    main()
