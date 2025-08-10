import numpy as np

#Normalised values used to keep code simple and as we arent using real-world units
G = 1
M = 1
c = 1

def bendLight(x, y, blackhole_r, steps=500, dt=0.5): #steps is similar to frames per second, #dt is intervals between each step smaller = more accurate
    path_x, path_y = [x], [y]
    vx, vy = 1.0, 0.0

    for _ in range(1000):
        d = np.sqrt(x**2 + y**2) # pythag to find distance form current (x,y) to center of blackhole - technicall -x and -y but when squared it doesnt matter

        if d  < blackhole_r:
            break

        #bendStrength = 2/(d**3 + 1e-6) # 1se+6 avoid division by 0 # this formula used to simulate gravity ---> psuedo-force heurestic formula
        bendStrength = (4*G*M)/(c**2 * (d**3 + 1e-6)) # 1se+6 avoid division by 0

        vx += bendStrength * (-x/d) * dt
        vy += bendStrength * (-y/d) * dt

        x += vx * dt
        y += vy * dt

        path_x.append(x)
        path_y.append(y)
    
    return path_x, path_y