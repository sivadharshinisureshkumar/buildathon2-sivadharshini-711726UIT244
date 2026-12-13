"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame, random
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

player = pygame.Rect(375, 540, 60, 20)       # x, y, width, height
ball = pygame.Rect(random.randint(0, 780), 0, 20, 20)
score = 0

running = True
while running:                                # THE GAME LOOP
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            print("Space pressed once")

    # 2. UPDATE
    keys = pygame.key.get_pressed()           # keys being held down
    if keys[pygame.K_LEFT]:  player.x -= 7
    if keys[pygame.K_RIGHT]: player.x += 7
    ball.y += 5                               # fall down
    if player.colliderect(ball):              # COLLISION!
        score += 1
        ball.topleft = (random.randint(0, 780), 0)
    if ball.y > 600:                          # missed it
        ball.topleft = (random.randint(0, 780), 0)

    # 3. DRAW
    screen.fill((20, 20, 30))
    pygame.draw.rect(screen, (0, 200, 255), player)
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
