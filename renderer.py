import pygame
from physics import particle,a,b

pygame.init()
screen = pygame.display.set_mode((1200,900))
trail = pygame.Surface((1200,900))
trail.fill("black")

class particle_style:
    def __init__(self,color,radius,trail_radius):
        self.color=color
        self.radius=radius
        self.trail_radius=trail_radius
        self.trail_color=tuple(int(c*0.7) for c in pygame.Color(color))

visuals={
    a:particle_style("orange",5,1),
    b:particle_style("skyblue",5,1)
}

def draw_particle(particle:particle,is_trail=False):
        if not is_trail:
            pygame.draw.circle(screen,visuals[particle].color,particle.position,visuals[particle].radius)
        else:
            pygame.draw.circle(trail,visuals[particle].trail_color,particle.position,visuals[particle].trail_radius)

def render(particles:list[particle],screen=screen,trail=trail):
    for p in particles:
        draw_particle(p,True)
    screen.blit(trail,(0,0))
    for p in particles:
        draw_particle(p)
    pygame.display.flip()