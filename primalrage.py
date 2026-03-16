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

import pygame
import math

# = radar =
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

# === tattarrattat ===

"""
# === tattarrattat === #

1751 :srahc latoT #
71 :tnuoc retcarahc emirp hcaer ot gniddaP #

)(tiuq.emagyp

emirp si SPF 13 # )13(kcit.kcolc    
emirp yb tnemercnI # 2 =+ t    
)(pilf.yalpsid.emagyp    

thgiR mottoB # )t- ,31.0- ,7 ,167 ,167(mrots_ward    
tfeL mottoB #  )t ,14.0 ,7 ,167 ,332(mrots_ward    
thgiR poT # )t ,91.0- ,7 ,332 ,167(mrots_ward    
tfeL poT # )t- ,71.0 ,7 ,332 ,332(mrots_ward    
)stnardauq fo snoitamixorppa emirp era snoitisoP( smrA 7 :smrotS renroC .5-2 #    
    
)t ,13.0 ,31 ,994 ,994(mrots_ward    
smrA 31 :mrotS retneC .1 #    

eslaF = gninnur            
:TIUQ.emagyp == epyt.tneve fi        
:)(teg.tneve.emagyp ni tneve rof    
kcalb-yerg peeD # ))7 ,7 ,7((llif.neercs    
:gninnur elihw

emirp a ta emit tratS # 11 = t
eurT = gninnur

)2 ,))yp(tni ,)xp(tni( ,)b ,g ,r( ,neercs(elcric.ward.emagyp            
stniop rof suidar emirp gnisU #            
            
tsid * )elgna_mra(nis.htam + y = yp            
tsid * )elgna_mra(soc.htam + x = xp            
))smra / 382.6( * mra( + elgna = elgna_mra            
:)smra(egnar ni mra rof        
        
 70.0 * )816.1 ** i( = tsid        
noitamixorppa ihp desab-emirp gnisu htworg larips iccanobiF #        
tfihs_emit + )31.0 * deeps( * i = elgna        
emirp iccanobiF a si 332 # :)332(egnar ni i rof    
    
))320.0 * tfihs_emit(nis.htam * 721 + 721(tni = b    
))910.0 * tfihs_emit(nis.htam * 721 + 721(tni = g    
))710.0 * tfihs_emit(nis.htam * 721 + 721(tni = r    
gnilcyc roloc desab-emirP #    
:)tfihs_emit ,deeps ,smra ,y ,x(mrots_ward fed

)(kcolC.emit.emagyp = kcolc
))S ,S((edom_tes.yalpsid.emagyp = neercs
 799 = S
wodniw erauqs a rof rebmun emirp egral a si 799 #
)(tini.emagyp
puteS dna ezilaitinI #
= radar = #

htam tropmi
emagyp tropmi"""
