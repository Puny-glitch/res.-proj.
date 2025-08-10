import bendLight #import other file
import numpy as np 
import matplotlib.pyplot as mpl 

xCoords = list(np.random.uniform(-10,-2,100))
yCoords = list(np.random.uniform(-10,10,100))
r = 2 #the radius of the blackhole

length = 100 #to simulate an infine light ray

circle = mpl.Circle((0,0), radius=r, color='black') # the black hole
ad = mpl.Circle((0,0), radius=r+0.5, color='orange') # the accretion disc (also allows for visibility of the black hole in space)

fig, ax = mpl.subplots()

ax.scatter(xCoords, yCoords, color='white', s=10)
ax.add_artist(ad) # drawn before blackhole so only the outer ring is visible tro simulate accretion disc
ax.add_artist(circle)

for i in range(0, len(xCoords)):
    x = xCoords[i]
    y = yCoords[i]
    path_x, path_y = bendLight.bendLight(x, y, r)
    ax.plot(path_x, path_y, "g-")

ax.set_facecolor('black')

ax.set_xticks([])
ax.set_yticks([])
ax.set_xlim(-10,10)
ax.set_ylim(-10,10)

ax.set_aspect('equal')

mpl.show()