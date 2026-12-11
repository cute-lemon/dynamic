from __future__ import annotations
import pygame
import physics
import experiment
import renderer
from config import dt,fps,upf


clock = pygame.time.Clock()
running = True


while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            
            print("max relative energy error:",experiment.experiment.max_E_error)
            print("max relative momentum error:",experiment.experiment.max_P_error)
            print("max relative angle momentum error:",experiment.experiment.max_L_error)
            running = False
  
    clock.tick(fps)
    for _ in range(upf):
        physics.step(physics.particles,dt)
        experiment.experiment.process()
    renderer.render(physics.particles)


pygame.quit()