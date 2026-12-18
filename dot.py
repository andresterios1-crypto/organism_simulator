import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))

running = True

x = 400
y = 300

clock = pygame.time.Clock()

def keep_in_boundaries(x, y, y_boundary, x_boundary):
    if x < 0:
        x = 0
    if y < 0:
        y = 0
    if x > x_boundary:
        x = x_boundary
    if y > y_boundary:
        y = y_boundary
    return x, y

while running:


    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT]:
        x+= 3
    if keys[pygame.K_LEFT]:
        x -= 3
    if keys[pygame.K_UP]:
        y -= 3
    if keys[pygame.K_DOWN]:
        y += 3
    x,y = keep_in_boundaries(x, y, 600, 800)
  
    clock.tick(60)
    pygame.draw.circle(screen, (100, 100, 100), (x, y), 10)
    pygame.display.flip()
    screen.fill((150, 150, 150))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


pygame.quit()