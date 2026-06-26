# imports
import random

def to_atoms(x):
    return [x[i:i+3] for i in range(0, len(x), 3)]


def hc(f, x0, eps, steps = 1000):
    # stochastic hill climber for continuous functions
    # assuming minimization

    current = x0

    for _ in range(steps):
        newc = [current[i] + random.uniform(-eps, eps) for i in range(len(x0))]
        if f(newc) <= f(current):
            current = newc

    return current

def dist(x, y):
    r = 0
    for i in range(len(x)):
        r += (x[i] - y[i]) ** 2
    return r ** 0.5

atoms = [
    [1, 1.5, 1.2],
    [0.5, 1.3, 0.2],
    [1.2, 0.3, 0.4]
]


x0 = [c for atom in atoms for c in atom]

nr_atoms = len(atoms)
def energy(x):
    atoms = to_atoms(x)
    e = 0
    for i in range(len(atoms)):
        for j in range(i+1, len(atoms)):
            r_ij = dist(atoms[i], atoms[j])
            e += 1/r_ij**12 - 2/r_ij**6
    return e



best = hc(energy, x0, eps=0.1, steps=1000)

print("Best flat vector:", best)
print("Best atoms:", to_atoms(best))
print("Energy:", energy(best))
