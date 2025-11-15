# Informational Boundary Reflection Verification (vOmega Law 43)
# ASCII-safe reflective boundary wave simulation.

import numpy as np

# Domain
N = 400
L = 1.0
x = np.linspace(0, L, N, endpoint=False)
dx = x[1] - x[0]

# Wave speed
c = 1.0
dt = 0.45 * dx / c

# Initial wave
psi_now = np.exp(-((x - 0.3)**2) / 0.002)
psi_prev = psi_now.copy()

def lap_reflect(f):
    g = f.copy()
    g[0] = f[1]
    g[-1] = f[-2]
    return (np.roll(g, -1) - 2*g + np.roll(g, 1)) / dx**2

norms = []

for _ in range(300):
    norms.append(np.sum(psi_now**2) * dx)
    lap = lap_reflect(psi_now)
    psi_next = 2*psi_now - psi_prev + (c*dt)**2 * lap
    psi_prev, psi_now = psi_now, psi_next

path = '/mnt/data/informational_boundary_reflection.py'
with open(path, 'w') as f:
    f.write(code)

print('Initial norm:', norms[0])
print('Final norm:', norms[-1])
print('Difference:', norms[-1] - norms[0])
