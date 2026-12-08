from __future__ import annotations
import pygame
import physics
import renderer

import matplotlib.pyplot as plt
from pygame import Vector2


clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            
            print("max relative energy error:",physics.max_energy,"dt:",dt)
            running = False
  
    clock.tick(120)
    dt=0.0001
    
    physics.step(physics.particles,dt)
    renderer.render(physics.particles)


pygame.quit()