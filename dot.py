import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))

running = True

x = 400
y = 300

clock = pygame.time.Clock()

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
    
    clock.tick(60)
    pygame.draw.circle(screen, (100, 100, 100), (x, y), 10)
    pygame.display.flip()
    screen.fill((150, 150, 150))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


pygame.quit()