import numpy as np
g=1
energy=0
momentum=0
max_energy=0

class particle:
    mass=1000000
    
    def __init__(self,position,velocity,acceleration) -> None:
        self.position=position
        self.velocity=velocity
        self.acceleration=acceleration

    def update(self,dt):
        self.velocity+=self.acceleration*dt
        self.position+=self.velocity*dt

a=particle(
    np.array([500,500],dtype=float),
    np.array([40,20],dtype=float),
    np.array([0,0],dtype=float))
b=particle(
    np.array([400,300],dtype=float),
    np.array([-40,-20],dtype=float),
    np.array([0,0],dtype=float))

particles=[a,b]


def gravity(particles:list[particle]):
    n=len(particles)
    forces=np.zeros((n,n,2),dtype=float)
    for i in range(n):
        for j in range(n):
            if i<j:
                r=particles[i].position-particles[j].position
                d=np.linalg.norm(r)
                forces[i][j]=-g*particles[i].mass*particles[j].mass*r/(d)**3
            else:
                forces[i][j]=-forces[j][i]
    acc=np.empty((n,2),dtype=float)
    for i in range(n):
        acc[i]=sum([forces[i][j] for j in range(n)])/particles[i].mass
    return acc

def acc_update(particles,force_div_m) -> None:
    n=len(particles)
    accelerations=force_div_m(particles)
    for i in range(n):
        particles[i].acceleration=accelerations[i]

def gravity_potential(particles):
    n=len(particles)
    poten_energy=0
    for i in range(n):
            for j in range(n):
                if i<j:
                    d=np.linalg.norm(particles[i].position-particles[j].position)
                    poten_energy+=-g*particles[i].mass*particles[j].mass/d
    return poten_energy

def measure_conservations(particles,potential_energy):
    energy=sum([0.5*b.mass*(np.linalg.norm(b.velocity))**2 for b in particles])+potential_energy(particles)
    momentum=sum([b.mass*b.velocity for b in particles])
    return energy,momentum

def step(particles,dt):
    for _ in range(100):
            acc_update(particles,gravity)
            for p in particles:
                p.update(dt)
            measure(particles)

def measure(particles):
    global max_energy
    
    energy,momentum=measure_conservations(particles,gravity_potential)
    rela_energy_error=(energy-ini_energy)/abs(ini_energy)
    if abs(rela_energy_error)>max_energy:
        max_energy=rela_energy_error
ini_energy,ini_momentum=measure_conservations(particles,gravity_potential)