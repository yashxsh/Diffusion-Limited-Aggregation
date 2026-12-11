import numpy as np
import matplotlib.pyplot as plt
L = 200
space = np.zeros((L,L),dtype = "bool")
space[L//2,L//2] = True 

particles = np.random.randint(0,L,size = (4000,2))
steps = 5000

def nbd(arr):
    x = arr[0]
    y = arr[1]
    return space[max(x - 1, 0):min(x + 2, L), max(y - 1, 0):min(y + 2, L)].any()

for _ in range(steps):
    step = np.random.randint(-1,2,size=(np.shape(particles)))
    for i in range(np.size(particles,0)):
        if space[particles[i, 0], particles[i, 1]]:
            step[i,:] = 0 
        elif nbd(particles[i,:]):
            step[i,:] = 0 
            space[particles[i, 0], particles[i, 1]]  = True 


    particles = (particles+step)%L

plt.imshow(space, cmap="inferno", origin="lower")
plt.axis("off")
plt.title(f"Multi-particle DLA ({space.sum()} sites)")
plt.show()



    