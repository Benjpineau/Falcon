#!/usr/bin/env python3

import matplotlib.pyplot as plt
import numpy as np
from pyDhd import *
from utils import *
from mpl_toolkits.mplot3d import Axes3D

done = False
dhdOpen()
k = 500
alpha = 0.1
beta = 1

def spring():
    dhdSetForce(-k*px,-k*py,-k*pz)
    

    
def mur(pos:Vecteur3d, norm:Vecteur3d, point:Vecteur3d):
    delta = pos - point
    proj = delta ** norm
    if proj <= 0:
        K = -proj*norm
        print(f"Force returned : {np.sign(k*K.x)*(np.exp(np.abs(k*K.x))-1) ,np.sign(k*K.y)*(np.exp(np.abs(k*K.y))-1), np.sign(k*K.z)*(np.exp(np.abs(k*K.z))-1)}")
        return np.sign(k*K.x)*(np.exp(np.abs(k*K.x))-1) ,np.sign(k*K.y)*(np.exp(np.abs(k*K.y))-1), np.sign(k*K.z)*(np.exp(np.abs(k*K.z))-1)
    else:
        print('Returned 0')
        return 0,0,0
        

def cube(pos:Vecteur3d, norm:Vecteur3d, point:Vecteur3d, side:float):
    '''point is the center of the cube
    norm is the normal of one of the faces !!! Do not chose (1,0,0)
    pos is the current position'''


    norm2 = (norm * Vecteur3d(1,0,0))
    norm3 = norm * norm2

    x,y,z = 0,0,0


    dx,dy,dz = mur(pos,-norm,point+norm*side)
    x+=dx 
    y+=dy 
    z+=dz 
    dx,dy,dz = mur(pos,norm,point-norm*side)
    x+=dx 
    y+=dy 
    z+=dz

    dx,dy,dz = mur(pos,-norm2,point+norm2*side)
    x+=dx 
    y+=dy 
    z+=dz
    dx,dy,dz = mur(pos,norm2,point-norm2*side)
    x+=dx 
    y+=dy 
    z+=dz

    dx,dy,dz = mur(pos,-norm3,point+norm3*side)
    x+=dx 
    y+=dy 
    z+=dz
    dx,dy,dz = mur(pos,norm3,point-norm3*side)
    x+=dx 
    y+=dy 
    z+=dz

    dhdSetForce(x,y,z)


def ext_cube(pos:Vecteur3d, norm:Vecteur3d, point:Vecteur3d, side:float):
    '''point is the center of the cube
    norm is the normal of one of the faces !!! Do not chose (1,0,0)
    pos is the current position'''


    norm2 = Vecteur3d(1,0,0)*norm
    norm3 = norm * norm2
    delta = pos - point
    eps = 0.000

    print(f"\n Overall delta from center : {delta} ")
    if (np.abs(delta.x) <= side+eps) and (np.abs(delta.y) <= side+eps) and (np.abs(delta.z) <= side+eps):

        x,y,z = 0,0,0
        d1 = delta**norm
        d2 = delta**norm2
        d3 = delta**norm3

        
        if (np.abs(delta.x) <= side/2) and (np.abs(delta.y) <= side/2) and (np.abs(delta.z) <= side/2):
            dhdSetForce(1000,1000,1000)
            pass

        print(f"d1 : {d1}, d2 : {d2}, d3 : {d3}")
        if np.abs(d1) <= side:
            dx,dy,dz = mur(pos,np.sign(d1)*norm,point+np.sign(d1)*norm*side)
            x+=dx 
            y+=dy 
            z+=dz

        if np.abs(d2) <= side:
            dx,dy,dz = mur(pos,np.sign(d2)*norm2,point+np.sign(d2)*norm2*side)
            x+=dx 
            y+=dy 
            z+=dz

        if np.abs(d3) <= side:
            dx,dy,dz = mur(pos,np.sign(d3)*norm3,point+np.sign(d3)*norm3*side)
            x+=dx 
            y+=dy 
            z+=dz
        
        print("Corrected Position")

        if (x!=0) and (y!=0) and (z!=0):
            X,Y,Z = 1/(alpha*x), 1/(alpha*y), 1/(alpha*z)
            X,Y,Z = np.sign(X)*(np.exp(beta*np.abs(X))-1) ,np.sign(Y)*(np.exp(beta*np.abs(Y))-1), np.sign(Z)*(np.exp(beta*np.abs(Z))-1)
            
            dhdSetForce(X,Y,Z)
         
 
        #dhdSetForce(x,y,z)
    else:
        dhdSetForce(0,0,0)

    
def glissiere(pos:Vecteur3d, norm:Vecteur3d, point:Vecteur3d, vitesse : Vecteur3d,eps = 0.005, k = 100,C=5, amp = 50, freq = 1000):
    
    #glissiere
    delta = pos - point
    d_axis = delta**norm.norm()
    distance = delta - d_axis*norm.norm()
    x,y,z = 0,0,0

    if distance.mod() > eps:

        x,y,z = -distance.x,-distance.y, -distance.z
        x, y, z = C*np.sign(k*x)*(np.exp(np.abs(k*x))-1) ,C*np.sign(k*y)*(np.exp(np.abs(k*y))-1),C* np.sign(k*z)*(np.exp(np.abs(k*z))-1)


    #Surface 
    f = Vecteur3d(0,0,0)
    Module = float(-amp*np.sin(pos.x*freq)*vitesse.x)
    f =  norm.norm()*Module

    dhdSetForce(f.x+x,y,z)


def mur_w_surf(pos:Vecteur3d, norm:Vecteur3d, point:Vecteur3d, vitesse : Vecteur3d, k = 100,C=5, amp = 50, freq = 1000):
    delta = pos - point
    proj = delta ** norm

    x,y,z = 0,0,0

    if proj <= 0:

        #Présence du mur:
        K = -proj*norm
        x+=C*np.sign(k*K.x)*(np.exp(np.abs(k*K.x))-1) 
        y+=C*np.sign(k*K.y)*(np.exp(np.abs(k*K.y))-1)
        z+= C*np.sign(k*K.z)*(np.exp(np.abs(k*K.z))-1)

        #Surface du mur:
        # u = vitesse*norm.norm()
        # f = Vecteur3d(0,0,0)
        # if u.mod() != 0:
        #     Module = float(-amp*np.sin(u**pos * freq)*(vitesse*u).mod())
        #     f = u.norm()*Module
        #     x+= f.x
        #     y+= f.z
        #     z+= f.z




    return x,y,z

    
    
pos = {'px':list(),
       'py':list(),
       'pz':list()}
force = {'fx':list(),
         'fy':list(),
         'fz':list()}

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

while(not done):
     ret, px, py,pz = dhdGetPosition()
     ret, vx, vy, vz = dhdGetLinearVelocity()
     ret, fx, fy,fz = dhdGetForce()
     

    #Stopping the simu######################


     done=dhdGetButton(0)


     #Call the method you want to execute here

    #MUUUUURRRRRRR
    #  Kor = mur(Vecteur3d(px,py,pz),Vecteur3d(0,0,-1),Vecteur3d(0,0,0))
    #  dhdSetForce(Kor[0],Kor[1],Kor[2])
     
     #######CUBE
     #cube(Vecteur3d(px,py,pz),Vecteur3d(0,1,0),Vecteur3d(0,0,0),side=0.025)

     #ext_cube(Vecteur3d(px,py,pz),Vecteur3d(0,1,0),Vecteur3d(0,0,0),side=0.04)


     #glissiere(Vecteur3d(px,py,pz),Vecteur3d(1,0,0),Vecteur3d(0,0,0), Vecteur3d(vx,vy,vz))

     Kor = mur_w_surf(Vecteur3d(px,py,pz),Vecteur3d(0,0,-1),Vecteur3d(0,0,0),Vecteur3d(vx,vy,vz),freq=10)
     dhdSetForce(Kor[0],Kor[1],Kor[2])
     

     #Serves to plot the effort:
     pos['px'].append(px)
     pos['py'].append(py)
     pos['pz'].append(pz)
     force['fx'].append(fx)
     force['fy'].append(fy)
     force['fz'].append(fz)

     print(px,py,pz)

#    print(done)
    
dhdClose()
#Plotting the effort
for p,f in [('px','fx'),('py','fy'),('pz','fz')]:
    plt.figure()
    plt.title(f'Force {f} en fonction de la Position {p}')
    scatter(pos[p],force[f])
    plt.show()

plot3D(pos)