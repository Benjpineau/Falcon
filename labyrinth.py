import matplotlib.pyplot as plt
import numpy as np
from pyDhd import *
from utils import *
import time 



def To_vec(vector:tuple):
    return Vecteur3d(vector[0],vector[1],vector[2])

#Init the program

dhdOpen()

#Initial parameter
initial_pose = Vecteur3d(0,0,0)
k = 500

directions = {'gauche':(0,-1,0),
              'droite':(0,1,0),
              'devant':(-1,0,0),
              'derriere':(1,0,0),
              'haut' : (0,0,1),
              'bas' : (0,0,-1)}


lab = ['devant','droite','droite','derriere','haut','gauche','derriere','haut']
centers = []
side = 0.015
#defining the center of each cube
for i,dir in enumerate(lab):
    if i == 0:
        centers.append(initial_pose)

    else :
        centers.append(centers[i-1] + To_vec(directions[lab[i-1]])*side)

def plot3D(pos):
    """
    Plots the 3D trajectory of the haptic device
    pos: dictionary containing lists of px, py, pz positions
    """
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    
    ax.plot(pos['px'], pos['py'], pos['pz'])
    ax.set_xlabel('X Position')
    ax.set_ylabel('Y Position')
    ax.set_zlabel('Z Position')
    ax.set_title('3D Trajectory')
    plt.show()

def place_to_center(pos,initial_pose = initial_pose, k=100):
    delta = pos - initial_pose
    if delta.mod() > 0.005:
        x,y,z = -np.sign(k*delta.x)*(np.exp(np.abs(k*delta.x))-1) ,-np.sign(k*delta.y)*(np.exp(np.abs(k*delta.y))-1), -np.sign(k*delta.z)*(np.exp(np.abs(k*delta.z))-1)
        dhdSetForce(x,y,z)



def mur(pos:Vecteur3d, norm:Vecteur3d, point:Vecteur3d):
    delta = pos - point
    proj = delta ** norm
    if proj <= 0:
        K = -proj*norm.norm()
        return np.sign(k*K.x)*(np.exp(np.abs(k*K.x))-1) ,np.sign(k*K.y)*(np.exp(np.abs(k*K.y))-1), np.sign(k*K.z)*(np.exp(np.abs(k*K.z))-1)
    else:
        return 0,0,0
    
def My_cube(pos,current_cube):
    def inv(tuple:tuple):
        if tuple == (None,None,None):

            return (None,None,None)
        else:
            return (-tuple[0],-tuple[1],-tuple[2])

    if current_cube == len(lab)-1:
            return current_cube
    else:
        x,y,z = 0,0,0
        norm_en = (None,None,None)
        norm_ex = directions[lab[current_cube]]
        if current_cube > 0:
            norm_en = directions[lab[current_cube-1]]
        


        for norm in [(0,1,0),(0,-1,0),(-1,0,0),(1,0,0),(0,0,1),(0,0,-1)]:
            if norm not in [inv(norm_en),norm_ex]:
                dx,dy,dz = mur(pos,-To_vec(norm),centers[current_cube]+To_vec(norm)*side/2)
                x+=dx
                y+=dy
                z+=dz

        dhdSetForce(x,y,z)

        delta = pos - centers[current_cube]
        if To_vec(norm_ex).norm()**delta > side/2:
            current_cube+=1
            print(f"Changed Cube ! Cube{current_cube}")
            print(f"Current walls : {lab[current_cube]}, the target and {lab[current_cube-1]} the former")
        else:
            if norm_en != (None,None,None):
                if -To_vec(norm_en).norm()**delta > side:
                    current_cube-=1
                    print(f"You went into the previous cube ! Cube{current_cube}")

        return current_cube
    
def labyrinth(cube_ini=0):
    current_cube = cube_ini
    done = False
    print('READY ?')
    init_time = time.time()
    pos = {'px':list(),
       'py':list(),
       'pz':list()}
    force = {'fx':list(),
         'fy':list(),
         'fz':list()}

    while (time.time() - init_time) < 3:
        ret, px, py,pz = dhdGetPosition()
        place_to_center(Vecteur3d(px,py,pz))

    print('\n GO !')
    print(f'La première direction est :{lab[0]}')
    while(not done):
     #retrieving pos and speed
     ret, px, py,pz = dhdGetPosition()
     ret, vx, vy, vz = dhdGetLinearVelocity()
     ret, fx, fy,fz = dhdGetForce()

     current_cube = My_cube(pos=Vecteur3d(px,py,pz),current_cube=current_cube)

     if current_cube == len(lab)-1:
         print("GAME OVER")
         done = True
         break

         #Serves to plot the effort:
     pos['px'].append(px)
     pos['py'].append(py)
     pos['pz'].append(pz)
     force['fx'].append(fx)
     force['fy'].append(fy)
     force['fz'].append(fz)
     
    
    #Stopping the simu
     done=dhdGetButton(0)
    plot3D(pos)


labyrinth()