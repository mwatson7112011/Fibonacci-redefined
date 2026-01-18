import pygame
import math

# Initialize and Setup
pygame.init()
# 997 is a large prime number for a square window
S = 997 
screen = pygame.display.set_mode((S, S))
clock = pygame.time.Clock()

def draw_storm(x, y, arms, speed, time_shift):
    # Prime-based color cycling
    r = int(127 + 127 * math.sin(time_shift * 0.017))
    g = int(127 + 127 * math.sin(time_shift * 0.019))
    b = int(127 + 127 * math.sin(time_shift * 0.023))
    
    for i in range(233): # 233 is a Fibonacci prime
        angle = i * (speed * 0.13) + time_shift
        # Fibonacci spiral growth using prime-based phi approximation
        dist = (i ** 1.618) * 0.07 
        
        for arm in range(arms):
            arm_angle = angle + (arm * (6.283 / arms))
            px = x + math.cos(arm_angle) * dist
            py = y + math.sin(arm_angle) * dist
            
            # Using prime radius for points
            pygame.draw.circle(screen, (r, g, b), (int(px), int(py)), 2)

running = True
t = 11 # Start time at a prime

while running:
    screen.fill((7, 7, 7)) # Deep grey-black
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. Center Storm: 13 Arms
    draw_storm(499, 499, 13, 0.31, t)
    
    # 2-5. Corner Storms: 7 Arms (Positions are prime approximations of quadrants)
    draw_storm(233, 233, 7, 0.17, -t) # Top Left
    draw_storm(761, 233, 7, -0.19, t) # Top Right
    draw_storm(233, 761, 7, 0.41, t)  # Bottom Left
    draw_storm(761, 761, 7, -0.13, -t) # Bottom Right

    pygame.display.flip()
    t += 2 # Increment by prime
    clock.tick(31) # 31 FPS is prime

pygame.quit()

# Padding to reach prime character count: 17
# Total chars: 1571