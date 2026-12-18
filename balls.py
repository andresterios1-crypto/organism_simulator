import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))

running = True

clock = pygame.time.Clock()

class Ball:
    def __init__(self, size, x, y, x_speed, y_speed, color):
        self.size = size
        self.x = x
        self.y = y
        self.x_speed = x_speed
        self.y_speed = y_speed
        self.color = color

    def moveBall(self):
        self.x += self.x_speed
        self.y += self.y_speed

    def keep_in_boundary(self, x_boundary, y_boundary):
        if self.x < 0:
            self.x_speed = -self.x_speed
        if self.y < 0:
            self.y_speed = -self.y_speed
        if self.x > x_boundary:
            self.x_speed = -self.x_speed
        if self.y > y_boundary:
            self.y_speed = -self.y_speed    

   

ball1 = Ball(10, 400, 300, 3, 3, (255, 0, 0))
ball2 = Ball(15, 200, 100, 1, 1, (0, 255, 0))
ball3 = Ball(5, 500, 600, 5, 5, (0, 0, 255))

balls = [ball1, ball2, ball3]


while running:



    clock.tick(60)

    
    for ball in balls:
        pygame.draw.circle(screen, ball.color, (ball.x, ball.y), ball.size)
        ball.moveBall()
        ball.keep_in_boundary(800, 600)
    pygame.display.flip()
    screen.fill((150, 150, 150))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


pygame.quit()