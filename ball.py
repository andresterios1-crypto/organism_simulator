import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))

running = True

x = 400
y = 300

clock = pygame.time.Clock()

def bouncing_ball(x, y, y_boundary, x_boundary, x_speed, y_speed):
    if x < 0:
        x_speed = -x_speed
    if y < 0:
        y_speed = -y_speed
    if x > x_boundary:
        x_speed = -x_speed
    if y > y_boundary:
       y_speed = -y_speed
    return x, y, x_speed, y_speed


y_speed = 3
x_speed = 3
while running:

    x, y, x_speed, y_speed = bouncing_ball(x, y, 600, 800, x_speed, y_speed)
    x += x_speed
    y += y_speed

    clock.tick(60)

    pygame.draw.circle(screen, (100, 100, 100), (x, y), 10)
    pygame.display.flip()
    screen.fill((150, 150, 150))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


pygame.quit()