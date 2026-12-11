import matplotlib as mpl
import numpy as np
import physics
from config import dt

norm=np.linalg.norm

class Experiment:
    max_E_error=0
    max_P_error=0
    max_L_error=0

    def __init__(self,system,dt):
        self.system=system
        self.dt=dt

        self.E0=system.energy.copy()
        self.P0=system.mom.copy()
        self.L0=system.ang_mom.copy()

        self.E_scale=self.system.ke+abs(self.system.pe)
        self.P_scale=sum(
            p.mass*norm(p.vel)
            for p in self.system.particles
        )
        self.L_scale=sum(
            p.mass*norm(np.cross(p.pos-self.system.com_pos,p.vel-self.system.com_vel))
            for p in self.system.particles
        )
    def process(self):
        self.E_error=(self.system.energy-self.E0)/self.E_scale
        self.P_error=norm(self.system.mom-self.P0)/self.P_scale
        self.L_error=norm(self.system.ang_mom-self.L0)/self.L_scale

        if self.max_E_error<self.E_error:
            self.max_E_error=self.E_error
        if self.max_P_error<self.P_error:
            self.max_P_error=self.P_error
        if self.max_L_error<self.L_error:
            self.max_L_error=self.L_error
experiment=Experiment(physics.sim_system,dt)
    
