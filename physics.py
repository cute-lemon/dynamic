from __future__ import annotations
import numpy as np
g=1

class System:

    def __init__(self,particles):
        self.particles=particles
        self.num=len(particles)
        self.total_mass=sum([particles[i].mass for i in range(self.num)])
        self.measure()

    def gravity_potential(self):
        n=self.num
        self.gpe=0
        particles=self.particles
        for i in range(n):
            for j in range(n):
                if i<j:
                    d=np.linalg.norm(particles[i].pos-particles[j].pos)
                    self.gpe+=-g*particles[i].mass*particles[j].mass/d


    def measure(self):
        particles=self.particles
        "pos and vel of center of mass"
        self.com_pos=sum(p.mass*p.pos for p in particles)
        self.com_vel=sum(p.mass*p.vel for p in particles)
        "total energy"
        self.gravity_potential()
        self.ke=sum([0.5*p.mass*(np.linalg.norm(p.vel))**2 for p in particles])
        self.pe=self.gpe
        self.energy=self.ke+self.pe
        "total momentum and ang_momentum"
        self.mom=sum(p.mass*p.vel for p in particles)
        self.ang_mom=sum(
            p.mass*np.cross(p.pos-self.com_pos,p.vel-self.com_vel)
            for p in particles
            )
        "the energy in the center of mass frame"
        self.com_energy=0.5*self.total_mass*(np.linalg.norm(self.com_vel))**2
        self.rel_energy=self.energy-self.com_energy

        

class Particle:
    mass=1000000
    
    def __init__(self,position,velocity,acceleration) -> None:
        self.pos=position
        self.vel=velocity
        self.acc=acceleration
        
    def update(self,dt):
        self.vel+=self.acc*dt
        self.pos+=self.vel*dt
        self.pos_rel_com=self.pos-sim_system.com_pos
        self.vel_rel_com=self.vel-sim_system.com_vel

a=Particle(
    np.array([500,500,0],dtype=float),
    np.array([45,20,0],dtype=float),
    np.array([0,0,0],dtype=float))
b=Particle(
    np.array([400,300,0],dtype=float),
    np.array([-40,-20,0],dtype=float),
    np.array([0,0,0],dtype=float))

particles=[a,b]
sim_system=System(particles)



def gravity_acc(particles:list[Particle]):
    n=len(particles)
    forces=np.zeros((n,n,3),dtype=float)
    for i in range(n):
        for j in range(n):
            if i<j:
                r=particles[i].pos-particles[j].pos
                d=np.linalg.norm(r)
                forces[i][j]=-g*particles[i].mass*particles[j].mass*r/(d)**3
            else:
                forces[i][j]=-forces[j][i]
    acc=np.empty((n,3),dtype=float)
    for i in range(n):
        acc[i]=sum([forces[i][j] for j in range(n)])/particles[i].mass
    return acc

def acc_update(particles,force_div_m) -> None:
    n=len(particles)
    accelerations=force_div_m(particles)
    for i in range(n):
        particles[i].acc=accelerations[i]

def step(particles,dt):
    acc_update(particles,gravity_acc)
    for p in particles:
        p.update(dt)
    sim_system.measure()
