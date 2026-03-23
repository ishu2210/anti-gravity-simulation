# physics.py

g = 9.8

def gravity_force(mass):
    return mass * g

def magnetic_force(k, distance):
    if distance == 0:
        return 0
    return k / (distance ** 2)
